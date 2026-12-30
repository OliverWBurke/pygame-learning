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
- Edge shots, hit with roughly the outer 40% of the paddle, are worth more. Hit them
  in a row to score 2, 3, 4 and then 5 points each. A normal hit ends the streak.
- Each ball speeds up every 3 hits.
- After 10 hits a second ball joins from the left. Miss one and you play on with the
  other, and a new one joins after 10 more hits.
- Miss your last ball and the game is over. Press any key except `M` to play again.
- Press `M` to turn the sound off or on.

Your top score is saved in your user data folder, such as
`~/.local/share/pygame-learning/` on Linux. Delete `top_score.txt` there to reset it.

## Project layout

```
src/pygame_learning/
├── __main__.py   command line entry point and main loop
├── game.py       game state, scoring and screen drawing
├── ball.py       ball movement and collisions
├── paddle.py     the mouse-controlled paddle
├── sounds.py     sound effects, generated in code
└── top_score.py  saving and loading the top score
examples/
└── text_generation.py   early experiment with drawing text
```

Run the example with `uv run examples/text_generation.py`.

## Development

[Ruff](https://docs.astral.sh/ruff/) handles linting and formatting, and
[ty](https://docs.astral.sh/ty/) checks types. uv installs both with the other
development dependencies.

```sh
uv run ruff check --fix   # lint, fixing what it can
uv run ruff format        # format
uv run ty check           # check types
```

To run these checks every time you commit, turn on the
[pre-commit](https://pre-commit.com/) hooks once after cloning:

```sh
uv run pre-commit install
```

## License

Released into the public domain under the [Unlicense](LICENSE.md).
