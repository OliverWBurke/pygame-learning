"""Command line entry point and main loop."""

import argparse
import sys

import pygame
from loguru import logger

from pygame_learning.game import Game
from pygame_learning.sounds import Sounds
from pygame_learning.top_score import load_top_score

FPS = 60
# Longest step to simulate, so a stutter can't make the ball jump across the screen
MAX_FRAME_SECONDS = 0.05


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="pygame-learning", description="A single-player Pong game."
    )
    parser.add_argument(
        "--debug_mode",
        "-db",
        action="store_true",
        help="If flag is set, will print debug level logs",
    )
    parsed_args = parser.parse_args()
    return parsed_args


def main() -> None:
    args = parse_args()
    # Replace loguru's default handler, which always logs at debug level
    logger.remove()
    logger.add(sys.stderr, level="DEBUG" if args.debug_mode else "INFO")
    pygame.init()

    sounds = Sounds()
    game_setup = Game(sounds, top_score=load_top_score())
    clock = pygame.time.Clock()

    while True:
        dt = min(clock.tick(FPS) / 1000, MAX_FRAME_SECONDS)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                game_setup.record_top_score()
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_m:
                    sounds.toggle_mute()
                elif game_setup.status == "game over":
                    game_setup = Game(sounds, top_score=game_setup.top_score)

        if game_setup.status == "playing":
            game_setup.update(dt)
            logger.debug(f"Score is {game_setup.score}")

        pygame.display.flip()


if __name__ == "__main__":
    main()
