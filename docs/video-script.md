# Two-minute video

Shot list in brackets. About 300 spoken words, a little over two minutes at a normal pace.

---

**[Screen: the noise figure, left column only]**

This is what TEM-view hands an autofocus script at half an electron per square angstrom: a clean image, sharp rings. With TEM-view's own noise, that dose is about one electron for every three pixels, and the rings are gone.

**[Screen: the agent chart]**

So I asked Claude to find the lowest dose at which this hackathon's own autofocus works. On the twin as supplied, it chose half an electron, five times out of five. Switch the noise on, and that dose fails every time. Given my referee's report, it tested on a repaired twin instead and chose twenty, five times out of five. That one works.

**[Screen: the list of laws]**

Twin Referee checks a twin against fourteen laws of electron microscopy. Each allowed range was fixed before testing, from published work or a full calculation, and the referee checks every source live through Valency's MCP server. An AI agent proposes experiments through MCP, but plain code measures every result and gives every verdict. The agent can't move a limit, can't test a law where it doesn't apply, and can't call a law broken until two different experiments break it.

**[Screen: the verdict figure]**

TEM-view breaks seven of the fourteen. Heat a thin crystal and its diffraction spots get brighter instead of dimmer. Graphene stops taking damage as soon as you leave TEM and STEM. A crystal sixteen times thicker gives the same dark-field signal.

**[Screen: the planted faults and sealed rounds tables]**

Six small patches fix all seven, and TEM-view's own tests still pass. To test the referee, I planted twenty-five faults, and it never accused the wrong law. In sealed rounds, where the twin was broken in secret, it found every fault its laws can see, and missed the one no law looks at. That's a small demonstration, not a blind test. Every log is in the repository.
