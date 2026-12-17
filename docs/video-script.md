# Two-minute video

Shot list in brackets. About 300 spoken words, a little over two minutes at a normal pace.

---

**[Screen: the noise figure, left column only]**

This is what TEM-view hands an autofocus script at half an electron per square angstrom: a clean image, sharp rings. With TEM-view's own noise, that dose is about one electron for every three pixels, and the rings are gone.

**[Screen: middle column appears]**

TEM-view is the digital twin used in this hackathon, and challenge 2 scores autofocus routines on it. If a twin gets the physics wrong, whatever we train on it learns the physics wrong, and nobody notices until a real microscope.

**[Screen: the list of laws]**

So I built Twin Referee. It holds fourteen laws of electron microscopy, each with an allowed range I fixed before testing, backed by published work or a full calculation. An AI agent proposes experiments and runs them through MCP, but plain code measures every result and gives every verdict. The agent can't move a limit, can't test a law where it doesn't apply, and can't call a law broken until two different experiments break it.

**[Screen: the verdict figure]**

TEM-view breaks seven of the fourteen. Heat a thin crystal and its diffraction spots get brighter instead of dimmer. Scripts get noise-free images at any dose. Graphene stops taking damage as soon as you leave TEM and STEM. A crystal sixteen times thicker gives the same dark-field signal.

**[Screen: the autofocus panel]**

Here's what that costs. The organisers' own autofocus example succeeds at half an electron per square angstrom on the twin as supplied. Switch on TEM-view's own noise and it needs about ten, twenty times the dose.

**[Screen: the planted faults and sealed rounds tables]**

Six small patches fix all seven, and TEM-view's own tests still pass. To test the referee, I planted twenty-five faults, and it never accused the wrong law. In eight sealed rounds it found all five faults its laws can see and named each cause. That's a small demonstration, not a blind test, and it missed the one fault no law looks at. Every log is in the repository.
