"""The mouse-controlled paddle."""

from typing import TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from pygame_learning.game import Game

# How long the glow from an edge shot takes to fade
GLOW_SECONDS = 0.25


class Paddle:
    def __init__(self, game_setup: "Game") -> None:
        self.game_setup = game_setup
        self.screen = game_setup.screen
        self.width = game_setup.BORDER_WIDTH
        self.height = int(self.game_setup.GAME_HEIGHT / 10)
        self.x_position = self.game_setup.SCREEN_WIDTH - self.width
        self.y_position = (self.game_setup.GAME_HEIGHT / 2) - (self.height / 2)
        self.colour = self.game_setup.colour
        self.bg_colour = self.game_setup.bg_colour
        self.glow = 0.0  # from 0 for none to 1 for full
        self.show()

    def get_position(self) -> tuple[float, float]:
        top = self.y_position
        bottom = self.y_position + self.height
        return top, bottom

    def hide(self) -> None:
        rect = pygame.Rect(self.x_position, self.y_position, self.width, self.height)
        pygame.draw.rect(self.screen, self.bg_colour, rect)

    def show(self) -> None:
        rect = pygame.Rect(self.x_position, self.y_position, self.width, self.height)
        colour = self.colour.lerp(self.game_setup.edge_shot_colour, self.glow)
        pygame.draw.rect(self.screen, colour, rect)

    def update(self, dt: float) -> None:
        self.hide()
        self.glow = max(0, self.glow - dt / GLOW_SECONDS)
        self.y_position = pygame.mouse.get_pos()[1]
        if self.y_position < self.width:
            self.y_position = self.width
        if self.y_position > self.game_setup.GAME_HEIGHT - self.height - self.width:
            self.y_position = self.game_setup.GAME_HEIGHT - self.height - self.width
        self.show()
