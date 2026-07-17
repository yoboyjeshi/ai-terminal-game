# Dragon Academy

A terminal-based grid game built in Python where you play as a novice dragon rider training in the volcanic highlands. Navigate dangerous terrain, collect lost dragon eggs, and avoid treacherous lava cliffs to hatch your very own dragon.

## The Story

You are a novice dragon rider training in the volcanic highlands. Dragon eggs are scattered across the treacherous terrain, hidden among volcanic rock and guarded by crumbling lava cliffs. Collect 10 eggs to prove your worth and earn the bond of a baby dragon. But beware — one wrong step onto a lava cliff, and your training ends.

## Features

- **WASD Movement** — Navigate the 5x5 volcanic grid using classic keyboard controls
- **Custom Emoji Theme** — 🧑‍🌾 Dragon Trainer, 🥚 Dragon Eggs, 🌋 Lava Cliffs, 🪨 Volcanic Rock
- **Boundary Collision** — Walls of volcanic rock block your path at the grid edges
- **Collectible System** — Eggs respawn at random locations after each pickup
- **Hazard System** — Lava cliffs spawn randomly, creating new danger every game
- **Win Condition** — Collect 10 dragon eggs to hatch a baby dragon
- **Lose Condition** — Step on a lava cliff and your training ends
- **Restart Support** — After winning or losing, choose to play again or exit cleanly
- **Score Tracking** — Live score display updates as you collect eggs

## How to Run

### Prerequisites

- Python 3.10 or higher
- A terminal that supports emoji rendering

### Play the Game

```bash
python game.py
```

### Run the Tests

```bash
pytest test_game.py -v
```

There are 15 tests covering movement, collision detection, hazard spawning, the game loop, and the restart system.

## Project Structure

```
ai-terminal-game/
├── game.py          # Main game logic, rendering, and game loop
├── test_game.py     # Pytest test suite (15 tests)
└── README.md        # This file
```

## What I Learned

### Iterative Development

This game was built one feature at a time — starting with a blank grid, then adding movement, then collectibles, hazards, scoring, and finally restart support. Each step built on a tested, working foundation. This taught me the value of small, incremental changes over trying to build everything at once.

### Engineering Prompts to Prevent Regression

When adding new features like hazards or the restart system, I had to be careful not to break existing functionality. By clearly describing what should *still* work after each change, I ensured that movement, boundary detection, and collectibles kept functioning correctly. Writing precise prompts — specifying both what to add and what to preserve — became a core skill.

### Automated Testing with Pytest

Writing 15 pytest tests gave me confidence that every feature works as intended. I learned to use `unittest.mock` to simulate player input and isolate functions like `clear_screen()` that interact with the terminal. Testing the game loop required mocking multiple layers (input, screen clearing, grid drawing), which taught me how to test code that's normally hard to verify.

### AI-Assisted Development

Using an AI coding assistant throughout this project showed me how to break complex problems into clear, testable steps. The best results came from being specific about requirements, asking for explanations of generated code, and verifying everything with tests before committing.

## Controls

| Key | Action |
|-----|--------|
| `W` | Move up |
| `A` | Move left |
| `S` | Move down |
| `D` | Move right |
| `quit` | Exit the game |
| `y/n` | Play again after win/loss |
