# Two-minute video

Shot list in brackets. Everything on screen is the Referee Court page (`docs/court/index.html`, or the GitHub Pages link once the
repository is public), recorded as a screen capture. About 320 spoken words, two minutes at a steady pace.

Before recording: open the page, choose "Sealed round 1", and have the "Your turn" tab reset.

---

**[Screen: the page header, then the Replay tab with Sealed round 1 at step 0]**

AI agents are starting to run electron microscopes, and they learn on digital twins. So who checks the twin, and who checks the agent?
This is Twin Referee.

**[Press Play. The agent's proposals appear on the left, the record in the middle, the verdicts on the right]**

An agent, Claude, proposes experiments through an MCP server, and says why. Plain code measures every result against limits that
were fixed before testing, and it only accepts an accusation when two different experiments break a law.

**[Press ⏭, then "Open it and check the fingerprint"]**

In this round the computer secretly planted a fault and committed a fingerprint of the answer first. The agent found it in eight
experiments, and the page checks the fingerprint right here.

**[Press "Verify the record", then "Change one number", then "Verify" again]**

Every line of the record carries the fingerprint of the line before. Your browser recomputes all of them. If I change one number to
hide a broken law, the chain turns red.

**[The 14 laws tab, tick "Only the laws TEM-view breaks", open one "Sources" and one "The fix"]**

On TEM-view, seven of fourteen laws break, through six causes. Scripts get noise-free images at any dose, and the dark-field signal
ignores thickness. Each law shows its source, checked live through Valency's MCP server, and the small patch that fixes it. With all
six patches, nothing breaks and TEM-view's own tests still pass.

**[Your turn tab: test 0.5 and 20, submit 0.5, show the red result and Claude's runs]**

Why it matters: I asked Claude for the lowest autofocus dose that works. On the twin as supplied it chose half an electron per square
ångström, five times out of five. That fails every time once the noise is on. After reading the referee's report it chose twenty,
which works. You can take its seat here.

**[How good is the referee? tab]**

Over twenty repeat audits, six laws break every time, and the repaired twin is never accused. Three Claude models given the same numbers
agreed on every confirmed break, but not one of them ever said "broken once", the warning the rule asks for. The code always does.

**[Back to the header: type "why can't Cc and dE be recovered?" and press Enter. Hover a green number, then click a source chip]**

You can also ask Claude. It answers only from this record, citing it, and code in your browser checks every number against the
entry it cites.

(If the Claude server is not switched on, the box searches instead. Then say: "You can also ask the record a question in plain
words. It answers only with what the record holds, and shows you where.")

The agent proposes. The code decides. And anyone can verify.
