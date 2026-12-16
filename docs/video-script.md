# Two-minute video

Shot list is in brackets. Spoken words only, about 300 of them, which is a little under two minutes at a normal pace.

---

**[Screen: a microscope image, perfectly clean]**

I sabotaged this microscope. Not this one, actually. A digital twin of one, which is where the AI agents that will run real microscopes
are being trained right now.

Here is the problem. If the twin gets the physics wrong, the agent learns it wrong, and nobody finds out until it reaches a real
instrument. So somebody has to check the twin. And the check cannot just be another language model, because a language model will agree
with whatever you show it.

**[Screen: the list of laws scrolling, with their limits and their papers]**

So I wrote fourteen laws of electron microscopy, each with the range it is allowed to fall in, fixed before I ran anything, each taken
from a published measurement. The agent reads a law, proposes an experiment with a reason, and runs it on the twin through MCP. Then
plain code, not the agent, measures the result and returns the verdict.

**[Screen: the referee refusing an experiment, then the verdict figure]**

The agent cannot change a limit. It cannot test a law where the law does not apply. It cannot accuse a law until two different
experiments have broken it. And every proposal is logged before it is measured.

TEM-view breaks seven of the fourteen. Heated atoms get brighter instead of dimmer. Scripts get images with no noise at any dose. Damage
stops the moment you leave imaging mode. Six small patches fix all seven, and TEM-view's own tests still pass.

**[Screen: the autofocus plot]**

Here is what that costs. The organisers' own autofocus example works at half an electron per square angstrom on the twin as supplied.
Put the noise back and it needs twenty times more.

**[Screen: the sealed rounds table]**

Does the referee actually work? I planted twenty-five faults, and then let the computer sabotage the twin in secret, eight times, with
the answers sealed. It found every fault the laws can see, named the cause, and never accused the wrong law.

It also missed one. That is in the write-up too.
