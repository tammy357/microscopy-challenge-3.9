# Twin Referee

## An AI agent drives a digital twin of an electron microscope. Plain code decides whether the laws of physics hold.

**Challenge 3.9, TEM-view Physics Audit. Machine Learning for Microscopy Hackathon 3.**

### Why

Agents that will one day run microscopes are being trained and tested on digital twins. A twin that gets the physics wrong teaches the
agent to be wrong, and nobody finds out until the agent reaches a real instrument. Somebody has to check the twin, and the check has to
be something other than the judgement of a language model, which will agree with whatever it is shown.

### What we built

Fourteen laws of electron microscopy, each with the range it is allowed to fall in, fixed before any experiment was run and taken from
published measurements. An agent reads a law, proposes an experiment with a reason, runs it on the twin through MCP, and files one
report. Plain code does everything that decides anything: it measures the quantity, compares it with the limits, and returns the verdict.

Four rules keep the agent honest. It cannot test a law where the law does not apply, and the referee refuses the experiment if it tries.
It cannot accuse a law until two different experiments have broken it. Every proposal is logged before it is measured, each log line
carrying a fingerprint of the line before it, so a changed or missing line shows. The final report is checked against that log, and
rejected if the log does not support it.

### What we found

TEM-view breaks 7 of the 14 laws. They share six causes, and for each cause there is a small patch. With the six patches in place the
same 37 experiments find nothing broken, and TEM-view's own test suite still passes unchanged (25 passed, 1 skipped, either way). Over 20
repeat audits, six of the seven break every time and damage-versus-voltage in 12 of 20; the repaired twin is never accused (0 of 280).

| Finding | TEM-view | Physics |
| --- | --- | --- |
| 1. Heated atoms gain weight | Heating a 2 nm crystal brightens its diffraction spots by 19 % | They should dim by about 9 % |
| 2. No shot noise for scripts | Images identical at 0.5 and 20,000 electrons per square angstrom | Noise falls as one over the square root of the dose |
| 3. Damage stops outside imaging | Graphene loses no atoms in diffraction, CBED, EDS, EELS, Ronchigram or holography | The same beam does the same damage |
| 4. The probe stays sharp | Dark-field images unchanged when the lens and gun get much worse | The lattice should lose 79 % of its contrast at 80 kV |
| 5. Thickness vanishes | 5 nm and 80 nm of crystal give the same dark-field signal | 80 nm should be about 11 times brighter |
| 6. Damage rises too fast | 2.5 times faster at 300 kV than at 200 kV | 1.13 times, from the knock-on cross-sections |

![Every standard experiment on both twins, each scaled so that its law's allowed range runs from 0 to 1.](verdicts.png)

Finding 1 also puts X-ray composition out by 30 to 40 % at high zoom, which is how the referee caught it twice. Two of the six are partly
documented, and the findings say so: energy spread is listed as a TEM-only setting, and damage is described as happening "in TEM/STEM".

The other seven laws hold, several of them well: focus rings within 2 %, the effect of energy spread on TEM images within 2 %, lattice
spacings within 0.1 %, thickness from energy loss within 4 %, and the 80 kV safe limit for graphene, the voltage dependence of radiolysis
and the contrast between elements all as they should be.

### What it costs

We ran the organisers' own autofocus example, unchanged, on ten misaligned microscopes per dose. On the twin as supplied it succeeds ten
times out of ten at half an electron per square angstrom, and returns the same ten scores there as at 20,000. Put the missing noise back
and it fails at 2 and becomes reliable at about 10 to 20. An agent tuned on this twin would choose a dose at least twenty times too low,
and challenge 2 of this hackathon is scored in that noiseless microscope.

### How good is the referee?

We planted 25 deliberate mistakes, one at a time, in the repaired twin, from a list written before any of them was run. The referee named
the right law in 18, confirmed by two independent experiments. In 3 it reported "broken once" and accused nothing, which is the rule
working as intended. It missed 4, exactly the 4 the list had marked as too small to see or outside what any of the laws look at. It never
accused a law wrongly.

Then the computer sabotaged the microscope in secret: eight sealed rounds, each with a random fault or none, each answer recorded as a
fingerprint before the first round, and a budget of 16 experiments instead of the 37 of a full audit. The agent found all five faults a
law can see, with the right cause, cleared both clean twins, and missed the one fault outside the laws, in 88 experiments against 296.
This is a demonstration, not a blind test: the agent was Claude in the same chat that wrote the code, the answers sat on the same machine,
and it had written the fault list. The fixed 37-experiment audit reaches the same verdicts on the same eight twins, so the agent's gain is
cost and explanation (88 experiments against 296, and a named cause), not detection.

### What we got wrong

Our first heating law was too broad: a full multislice calculation showed that spots can brighten on heating in thick crystals, so the law
is now limited to 3 nm and the referee refuses thicker samples. The referee accused the focus rings before we noticed that the twin quietly
limits the defocus knob. Two composition runs disagreed because one X-ray spectrum was too noisy. Three measurements were rebuilt for bias
or noise. No allowed range has moved since the laws were written, but after the first audit we raised the doses of the damage experiments, which is
what confirmed the damage-versus-voltage break; `scripts/check_limits.py` lists every such change from the git history.

### Limits

The referee only sees what its laws look at. The repaired twin is not a correct microscope: diffraction is still single scattering, and
4D-STEM, CBED and Ronchigrams still have no noise. The patches are suggestions for TEM-view's author and have not been reviewed by him.
Similar auditors exist for other kinds of simulator; our searches found none for a microscope, which does not prove there is none.

### Reproduce

`sh scripts/get_twin.sh && python -m twin_referee audit --twin original` runs the whole audit in under two minutes, and each finding also
comes as a few lines that use only the organisers' own `temview_kit`. There is a Colab notebook that runs it from nothing. Claude (Opus
5.5) wrote the code, ran the experiments and was the agent; the verdicts come from code, not from Claude. Valency MCP found the paper
behind every law, and the query that found it is stored next to the law. The first six checks were repeated independently in Colab by a
team member.

**Code, logs and findings: REPO_URL**
