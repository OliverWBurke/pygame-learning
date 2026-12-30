"""Command line entry point and main loop."""

import argparse
import sys

import pygame
from loguru import logger

from pygame_learning.game import Game

FPS = 60
# Longest step to simulate, so a stutter can't make the ball jump across the screen
MAX_FRAME_SECONDS = 0.05


def parse_args():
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


def main():
    args = parse_args()
    # Replace loguru's default handler, which always logs at debug level
    logger.remove()
    logger.add(sys.stderr, level="DEBUG" if args.debug_mode else "INFO")
    pygame.init()

    game_setup = Game()

    clock = pygame.time.Clock()

    while True:
        dt = min(clock.tick(FPS) / 1000, MAX_FRAME_SECONDS)

        if game_setup.status == "playing":
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    pygame.display.quit()
                    pygame.quit()
                    sys.exit()
            game_setup.update(dt)
            logger.debug(f"Score is {game_setup.score}")

        if game_setup.status == "game over":
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    pygame.display.quit()
                    pygame.quit()
                    sys.exit()
                if e.type == pygame.KEYDOWN:
                    game_setup = Game(
                        top_score=max(game_setup.score, game_setup.top_score)
                    )

        pygame.display.flip()


if __name__ == "__main__":
    main()
