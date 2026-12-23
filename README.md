# Frost Fright

An Oregon Trail–style survival game set in the Arctic, written in Python with pygame. I built it over six assignments in COMP 1405 (Introduction to Computer Science I) at Carleton University, Fall 2026. This repo holds the final version (Assignment 6).

![Map of the trail](map_and_graph_for_101413364.png)

## What it does
- A splash screen with a border-drawn title.
- A shop where you buy supplies, which go into an inventory.
- A journey across 8 Arctic landmarks:
  - Frostpeak, Icefall, Tundra Flats, Sealhaven, Whitewood, Driftfloe, Glacier and Aurora;
  - there are forks in the trail, so you choose your route;
  - each leg shows its distance and an animated wagon sprite.
- The trail map is stored as an **adjacency matrix** (a list of lists of booleans), with a matching distance matrix.
- Landmark descriptions are read from a text file into a dictionary.
- A trail menu that lets you continue, change pace, take an **Arctic quiz** for bonus supplies, or exit.
- Random events and weather, three paces, and a debug mode (`python comp1405_f26_101413364_assignment_06.py DEBUG_MODE`).

## Running it
The game needs the course's base module, `updated_base_module_for_101413364.py`. That file was written by the course instructor and isn't mine to publish, so it isn't included here.

Put the base module in this folder, then run:

```bash
pip install pygame
python comp1405_f26_101413364_assignment_06.py
```

## Notes
- Course rules: the only imports allowed were the base module, `random` and `sys`, and global variables weren't allowed.
- The landmark descriptions and quiz questions were written with ChatGPT, as the assignment required. This is credited in the game's credits screen.
- The landmark images were generated with Gemini for the optional bonus (credited in the game).
- The wagon sprites are from game-icons.net (credited in the game).
