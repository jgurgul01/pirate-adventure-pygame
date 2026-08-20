# Pirate Adventure (Pygame 2D Mini-Games & Storyline)

A narrative-driven 2D adventure game developed in Python using **Pygame**, featuring interactive dialogue sequences and three distinct arcade mini-games.

## Project Overview
The game follows a pirate crew searching for a hidden island treasure. To unlock the treasure chest, the player must progress through storyline scenes and solve mini-game challenges to obtain code digits.

## Mini-Games Included
- **Memory Card Match:** A dynamic tile-flipping memory puzzle with randomized layouts and matching detection.
- **Heart Catcher Arcade:** A lane-based reflex mini-game with progressive difficulty, speed scaling, and obstacle avoidance (bombs).
- **Labyrinth / Maze Runner:** A grid-based maze crawler with collision detection, item collection, and roaming enemy AI.

## Technical Highlights
- **Modular Game Architecture:** Dynamic module importing and state transitions between narrative scenes and standalone mini-game loops.
- **Custom Text Engine:** Dynamic word-wrapping, paragraph splitting, and typewriter text animation effects.
- **Resource Management:** Bundled asset loader supporting executable packaging via PyInstaller (`_MEIPASS`).
- **Collision & Physics:** Grid-based movement interpolation and sprite bounding-box collision handling.

## Tech Stack
- **Language:** Python 3
- **Framework:** Pygame
- **Packaging:** PyInstaller

## How to Run
1. Install dependencies:
   ```bash
   pip install pygame
> **Note:** Asset files (images/sprites) are omitted from this repository for licensing reasons. The codebase showcases the core game architecture, event loops, and collision mechanics.
