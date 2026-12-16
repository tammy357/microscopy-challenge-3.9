# Twin Referee

**An AI agent runs experiments on a digital twin of an electron microscope. Plain code decides whether the laws of physics hold.**

Entry for challenge 3.9, TEM-view Physics Audit, at the Machine Learning for Microscopy Hackathon 3 (December 2026).

AI that drives microscopes is now trained and tested on digital twins. If the twin gets the physics wrong, the AI learns it wrong, and
nobody finds out until it reaches a real microscope. Twin Referee checks a twin against 14 laws of physics, with the limits fixed in
advance. We ran it on TEM-view, the twin used in this hackathon.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tammy357/microscopy-challenge-3.9/blob/main/notebooks/twin_referee.ipynb)

## What we found

TEM-view breaks 7 of the 14 laws. Each one was broken by at least two different experiments. The seven share six causes, and for each
cause there is a small fix. With the fixes in place, the same tests find nothing broken.

We repeated the whole audit 20 times on each twin, because damage and X-ray counts are random and the twin has no seed
(`evidence/repeats/`). Six of the seven break in every run. The seventh, damage from 200 to 300 kV, is confirmed in 12 of 20 runs and broken
by only one of its two experiments in the rest: its margin is small in the standard audit, although the dedicated reproduction measures
2.5 to 2.8 times against 1.13 in five runs out of five. The repaired twin passes all 14 laws in all 20 runs: no false accusation in 280
verdicts, and one "undecided".

![Every experiment on both twins against the allowed range](docs/verdicts.png)

| Finding | TEM-view | Physics | Who gets hurt |
| --- | --- | --- | --- |
| [1. Heated atoms gain weight](findings/01-atoms-gain-weight.md) | Heating a 2 nm crystal makes its diffraction spots 19 % brighter | They should get 9 % dimmer | Students learn the opposite of Debye-Waller damping. The same fault puts X-ray composition off by 30 to 40 % at high zoom |
| [2. No shot noise for scripts](findings/02-no-shot-noise.md) | Images are identical at 0.5 and 20,000 electrons per square angstrom | Noise should fall as one over the square root of the dose | Anything trained on this data learns that dose does not matter |
| [3. Damage stops outside imaging](findings/03-damage-stops.md) | Graphene loses no atoms in diffraction, CBED, EDS, EELS, Ronchigram or holography | The same beam does the same damage | An agent learns that these modes are free |
| [4. The probe stays sharp](findings/04-probe-stays-sharp.md) | Dark-field images do not change when the lens and gun get much worse | The lattice should lose 79 % of its contrast in our 80 kV test | 80 kV scanning looks far better than it is |
| [5. Thickness vanishes](findings/05-thickness-vanishes.md) | 5 nm and 80 nm of crystal give the same dark-field signal | 80 nm should be 11 times brighter | Nobody can measure thickness or compare two images |
| [6. Damage rises too fast](findings/06-damage-too-steep.md) | 2.5 times faster at 300 than at 200 kV | 1.13 times | 300 kV is ruled out for the wrong reason |

TEM-view gets the other seven right, several of them very well: focus rings within 2 %, the effect of energy spread on TEM images within
2 %, lattice spacings within 0.1 %, thickness from energy loss within 4 %, and also the 80 kV safe limit for graphene, the voltage dependence
of radiolysis, and the contrast between elements.

Two of the six are partly written down in TEM-view's documentation, and the findings say so: energy spread is listed as a setting for TEM
only, and graphene damage is described as happening in TEM and STEM.

## Why it matters: an autofocus that works in the dark

We ran the organisers' own autofocus example, unchanged, on ten misaligned microscopes per dose.

![Heating against thickness, and autofocus against dose](docs/consequences.png)

| Dose (electrons per square angstrom) | 0.5 | 2 | 5 | 10 | 20 | 50 | 400 | 20,000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TEM-view as supplied | 10/10 | 10/10 | | 10/10 | | 10/10 | 10/10 | 10/10 |
| with the noise fix only | | 0/10 | 6/10 | 10/10 | 10/10 | 10/10 | 10/10 | |
| with all six fixes | | 0/10 | 0/10 | 5/10 | 10/10 | 10/10 | 10/10 | 10/10 |

On the twin as supplied it succeeds every time at half an electron per square angstrom. Put the missing noise back and it fails at 2 and
becomes reliable at about 10 to 20. An agent trained on the original would pick a dose at least 20 times too low.

## Run it

You need Node.js 20 or later, Python 3.10 or later and git.

```bash
pip install -r requirements.txt
sh scripts/get_twin.sh                            # fetches TEM-view at the organisers' pinned version
python -m twin_referee audit --twin original      # 37 experiments, one to two minutes
python -m twin_referee audit --twin repaired      # the same with the six fixes
sh scripts/reproduce_all.sh                       # six short scripts, one per finding, using only the hackathon kit
python -m pytest                                  # 12 tests of the referee itself, no simulator needed
python scripts/check_limits.py                    # proves no law's limits were moved after it was written
```

TEM-view's own test suite passes on both twins, so the six fixes break nothing it tests: 25 passed and 1 skipped either way
(`evidence/temview_own_tests.json`).

## Let an agent do it

The referee is an MCP server, so Claude or any other MCP client can drive the microscope:

```json
{"mcpServers": {"twin-referee": {"command": "python", "args": ["-m", "twin_referee.server", "--twin", "original"], "cwd": "/path/to/twin-referee"}}}
```

The agent reads the laws, proposes an experiment with a reason, runs it, and files one report. It cannot change a limit, a formula or a
verdict. It cannot test a law where the law is not valid. It cannot accuse a law that two different experiments have not already broken. Every
proposal is logged before it is measured, and each line of the log carries a fingerprint of the line before, so a changed or missing line shows.

In [one session on the original twin](evidence/agent_session_original.jsonl) the agent tried to count an 80 nm crystal as evidence for finding 1 and was refused. It
also found where X-ray composition starts to be usable: wrong by 27 % in a 6.5 nm field, within 8 % at 8 nm.

## How good is the referee?

**Planted faults.** We put 25 deliberate mistakes, one at a time, into the repaired twin. The list was written before any of them was run.

| What happened | Faults | |
| --- | --- | --- |
| The referee named the right law, confirmed by two independent experiments | 18 | including every one of the six real findings above |
| The right law was broken by one experiment only, so the referee reported "broken once" and accused nothing | 3 | no relativity in the wavelength, doubled spherical aberration, noise that ignores the dose |
| Not seen, as the fault list predicted | 4 | three are deliberately smaller than the limits (half the thermal motion, a 0.5 % camera scale error, Z^1.85 instead of Z^1.7); the fourth doubles the oxygen X-rays, which no law here can see |
| A law wrongly accused | 0 | |

The referee is deliberately slow to accuse, and the middle row is that choice showing up: in all three the agent then confirmed the fault
with one or two extra experiments of its own choosing, and named the cause. The agent was told what kinds of fault exist, so those three
are a demonstration and not a blind test.

**Sealed rounds.** The computer sabotaged the microscope in secret, at random, and wrote a fingerprint of each answer to
`evidence/sealed/fingerprints.json` before the first round was played. The agent then had at most 16 experiments per round, instead of the 37
of a full audit, to say what was wrong, or that nothing was.

| Round | What was planted | What the agent said |
| --- | --- | --- |
| 1 | dark field rescaled to its own maximum | found, right cause |
| 2 | dark-field signal following the square root of thickness | found, right cause |
| 3 | nothing | nothing wrong |
| 4 | nothing | nothing wrong |
| 5 | thermal motion removed | found, right cause |
| 6 | damage rising too steeply with voltage | found, right cause |
| 7 | dark-field signal following the square root of thickness | found, right cause |
| 8 | oxygen X-rays doubled | nothing wrong — **missed** |

Five of the five faults that a law can see were found with the right cause, two clean twins were correctly cleared, and the one fault
outside the laws was missed. It took 88 experiments in all, against 296 for the eight full audits.

This is a small demonstration and not a blind test. The agent was Claude, in the same chat that wrote this code. During the rounds it used
only the referee's MCP tools, but the answers sat in a file on the same machine, so that it did not look is something you have to take on
trust. It had also written the list of possible faults, so it knew the kinds of fault that exist, though not which one it was facing.

The fixed 37-experiment audit reaches the same verdict as the agent on all eight twins (`evidence/faults/`, `evidence/audits/repaired.json`).
The agent does not find more. What it adds is reaching the verdict in 88 experiments instead of 296, and saying what the cause is.

## What went wrong on the way

These are in the logs (`evidence/first_run`, `evidence/second_run`, and the commit history).

- Our first heating check used a 15 nm crystal and expected every spot to dim. A full calculation showed that this is only true for very thin
  crystals. The law is now limited to 3 nm.
- Two runs of the first composition check disagreed (x1.18 and x1.25, with the limit at x1.20), because one X-ray spectrum was too noisy. We
  repeated it with 50 times more counts.
- The referee accused the focus rings. It had compared them with the defocus we asked for, but with the corrector off the twin limits the
  knob to 150 nm and says so in its reply to `set()`, which our code ignored. It now reads the knob back.
- Three measurements were too coarse or biased and were rebuilt. No allowed range has moved since the laws were first written, but the
  standard experiments did change once, after the first audit: the four damage laws got higher doses, radiolysis lower ones, and Z-contrast
  a fixed convergence angle. The higher dose is what turned damage-versus-voltage from "broken once" into a confirmed break, so it is the
  least secure of the seven. [`scripts/check_limits.py`](scripts/check_limits.py) reads every commit and lists each of these changes.
- Our first autofocus comparison ran on microscopes with settings left over from other tests. It was repeated from fresh starts.

## Limits

- The referee only sees what its 14 laws look at. It missed doubled oxygen X-rays, for example, because it compares composition between zooms and not with
  an absolute standard.
- The repaired twin is not a correct microscope. It still treats diffraction as single scattering, so thick crystals stay wrong, and 4D-STEM, CBED and
  Ronchigrams still have no shot noise.
- The fixes are suggestions for the author of TEM-view. They have not been reviewed by him.
- Similar auditors exist for other kinds of simulator. Our searches found none for a microscope, which does not prove that there is none.

## How AI and Valency were used

- **Claude** (Anthropic, Opus 5.5), in a Claude chat, wrote most of the code and text, ran the experiments, and was the agent in the sealed rounds. The
  verdicts come from code and not from Claude. The team set the goal, approved the choice of challenge, and repeated the first six checks independently on
  Google Colab ([notebook](evidence/independent_run_colab.ipynb)).
- **Valency MCP** found the paper behind every law. The search that found each one is stored next to the law in
  [`laws.py`](twin_referee/laws.py), and the agent can ask for it with the `why` tool. Three searches changed the work: the graphene cross-section papers led to
  finding 6, the formula of Malis et al. became an independent check that TEM-view passes, and the SrTiO3 brightness measurements of LeBeau et al. set the
  standard for finding 5.

## What is in here

| Folder | Contents |
| --- | --- |
| `twin_referee/` | the laws, the measuring tools, the verdict rules, the MCP server, the planted faults, the sealed rounds |
| `findings/` | six reports in the challenge's template, each with a short script |
| `fixes/` | the six fixes as small patches |
| `evidence/` | every log behind the numbers above |
| `notebooks/` | a Colab notebook that repeats the audit |
| `scripts/` | fetching the twin, reproductions, figures, reference calculations |

## Credits and licence

TEM-view is by Roberto dos Reis (<https://github.com/Advanced-EM/TEM-view>) and is used under the TEM-view hackathon license. It is not included here;
`scripts/get_twin.sh` fetches it. The patches in `fixes/` and the fault list in `twin_referee/faults.py` quote short pieces of its code so that the results can be
reproduced, and those pieces stay under his licence. The reference calculations use abTEM. Everything else is under the MIT licence.
