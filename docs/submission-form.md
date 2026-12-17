# Answers for the submission form

**Project title**
Twin Referee: auditing a microscope digital twin against 14 laws of physics

**Problem number**
3.9 (TEM-view Physics Audit)

**Description** (480 characters; the limit is 500)
TEM-view, the digital twin used in this hackathon, breaks 7 of 14 laws of electron microscopy. Heated thin crystals give brighter diffraction spots instead of dimmer ones, scripts get noise-free images at any dose, and graphene stops taking beam damage outside TEM and STEM. An AI agent runs experiments through MCP, but plain code gives every verdict against limits fixed in advance, and a law only counts as broken when two experiments break it. Six small patches fix all seven.

**Modality / theme tags**
TEM/STEM, Digital Twin, AI agents, Valency MCP, Claude API credits

**Keywords**
digital twin, physics audit, agentic AI, MCP, falsification, electron microscopy, shot noise, Debye-Waller, knock-on damage, benchmark
integrity

**Number of team members**
1

**Public code link**
https://github.com/tammy357/microscopy-challenge-3.9

**Video**
YouTube, unlisted

**Write-up**
docs/summary.pdf in the repository

**How AI was used**
Built by one person with Claude (Anthropic, Opus 5.5) as an AI assistant. Claude wrote most of the code and text and ran the experiments
under my direction. I chose the challenge, set the goals and the rules, checked the results, and repeated the first six checks
independently in Colab. The verdicts come from code, not from Claude. Valency MCP found the paper behind every law.
