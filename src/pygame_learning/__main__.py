"""Command line entry point and main loop."""

import argparse
import logging
import sys
from time import sleep

import pygame

from pygame_learning.game import Game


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
    if args.debug_mode:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)
    pygame.init()

    game_setup = Game()

    while True:
        if game_setup.status == "playing":
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    pygame.display.quit()
                    pygame.quit()
                    sys.exit()
            sleep(0.05)
            game_setup.update()
            logging.debug(f"Score is {game_setup.score}")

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
            sleep(0.05)


if __name__ == "__main__":
    main()
