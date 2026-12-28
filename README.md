# Three-Lane Runner AI

An original 2D endless runner built with Python and pygame-ce. The single-player game is playable. Later, a scripted bot and a neural-network bot will use the same simulation as the keyboard player.

## Run locally

Install pygame-ce in the Python environment you use for the project:

```bash
python -m pip install pygame-ce
```

From the repository root, run:

```bash
python 1-player/main.py
```

In VS Code, open `1-player/main.py` and choose **Run Python File**.

## Controls

- **Left / Right Arrow** changes lanes.
- **R** restarts the same course and resets the score.

You earn one point for each obstacle you pass. A collision ends the run.

## Roadmap

1. Add a scripted bot as a baseline.
2. Train a small neural network by evolving its weights, then compare it with the scripted bot on courses held out from training.
3. Replay a trained bot in the game window and measure how fast the simulation runs with graphics off.
