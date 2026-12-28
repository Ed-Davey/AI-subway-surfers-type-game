# Three-Lane Runner AI

An original 2D endless runner for learning how game AI works. The project starts with a keyboard-controlled game in Python and pygame-ce. Later, a scripted bot and a neural-network bot will play by sending actions to the same simulation.

## Project status

The first milestone is a playable single-player runner. Use the arrow keys to dodge obstacles across three lanes, earn a point for each obstacle you pass, and press **R** to restart the same seeded course.

## Roadmap

1. Build the keyboard-controlled runner with scoring, collisions, and repeatable courses.
2. Add a scripted bot as a baseline.
3. Train a small neural network by evolving its weights, then compare it with the scripted bot on courses held out from training.
4. Replay a trained bot in the game window and measure how fast the simulation runs with graphics off.
