# pygame-learning

A small single-player Pong game, written to learn [pygame](https://www.pygame.org/).
The ball bounces off three walls and you guard the fourth.

![The game mid-rally, with the paddle on the right-hand side](docs/screenshot.png)

## Running it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/), which
takes care of Python and the dependencies.

```sh
git clone https://github.com/OliverWBurke/pygame-learning.git
cd pygame-learning
uv run pygame-learning
```

Add `--debug_mode` (or `-db`) for more detailed logs.

## How to play

- Move the mouse up and down to control the paddle.
- Aim with the paddle: the middle sends the ball back flat, and the edges send it
  off at an angle. The closer to the edge, the more the paddle and ball glow amber.
- Each time you return the ball you score a point.
- The ball speeds up every 3 points.
- Miss it and the game is over. Press any key except `M` to play again.
- Press `M` to turn the sound off or on.

Your top score is kept until you close the window.

## Project layout

```
src/pygame_learning/
├── __main__.py   command line entry point and main loop
├── game.py       game state, scoring and screen drawing
├── ball.py       ball movement and collisions
├── paddle.py     the mouse-controlled paddle
└── sounds.py     sound effects, generated in code
examples/
└── text_generation.py   early experiment with drawing text
```

Run the example with `uv run examples/text_generation.py`.

## Development

[Ruff](https://docs.astral.sh/ruff/) handles linting and formatting, and is
installed by uv with the other development dependencies.

```sh
uv run ruff check --fix   # lint, fixing what it can
uv run ruff format        # format
```

## License

Released into the public domain under the [Unlicense](LICENSE.md).
