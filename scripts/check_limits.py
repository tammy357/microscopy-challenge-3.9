"""Prints every change to a law's allowed range across the whole git history.

The claim this checks: no limit was moved after the law was first written, so no law was loosened to make a result come out.

    python scripts/check_limits.py
"""
import ast
import subprocess
import sys


def bands(commit):
    """{law id: (low, high)} as that commit's laws.py declared them, read without importing it."""
    src = subprocess.run(["git", "show", f"{commit}:twin_referee/laws.py"], capture_output=True, text=True).stdout
    out = {}
    for node in ast.walk(ast.parse(src)) if src else ():
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "Law" and len(node.args) >= 4:
            name = ast.literal_eval(node.args[0])
            arg = node.args[3] if isinstance(node.args[3], ast.Tuple) else next((k.value for k in node.keywords if k.arg == "band"), None)
            band = eval(ast.unparse(arg), {"__builtins__": {}}) if arg is not None else None  # arithmetic such as (1 / 1.2, 1.2)
            if band:
                out[name] = tuple(round(float(x), 6) for x in band)
    return out


previous, first, moved = {}, None, False
for line in subprocess.run(["git", "log", "--reverse", "--format=%h %s"], capture_output=True, text=True).stdout.splitlines():
    commit, _, subject = line.partition(" ")
    now = bands(commit)
    if not now:
        continue
    if first is None:
        first = commit
        print(f"{commit}  {len(now)} laws first written ({subject})")
    for law, band in now.items():
        was = previous.get(law)
        if was is None and previous:
            print(f"{commit}  {law} added as {band}")
        elif was is not None and was != band:
            print(f"{commit}  {law} MOVED from {was} to {band}")
            moved = True
    for law in previous.keys() - now.keys():
        print(f"{commit}  {law} removed")
        moved = True
    previous = now

print(f"\n{len(previous)} laws now.", "A limit moved; see above." if moved else "No limit has moved since the law was written.")
sys.exit(1 if moved else 0)
