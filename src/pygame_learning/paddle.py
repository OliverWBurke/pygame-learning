"""The mouse-controlled paddle."""

import pygame


class Paddle:
    def __init__(self, game_setup):
        self.game_setup = game_setup
        self.screen = game_setup.screen
        self.width = game_setup.BORDER_WIDTH
        self.height = int(self.game_setup.GAME_HEIGHT / 10)
        self.x_position = self.game_setup.SCREEN_WIDTH - self.width
        self.y_position = (self.game_setup.GAME_HEIGHT / 2) - (self.height / 2)
        self.colour = self.game_setup.colour
        self.bg_colour = self.game_setup.bg_colour
        self.show()

    def get_position(self):
        top = self.y_position
        bottom = self.y_position + self.height
        return top, bottom

    def hide(self):
        rect = pygame.Rect(self.x_position, self.y_position, self.width, self.height)
        pygame.draw.rect(self.screen, self.bg_colour, rect)
        pygame.display.flip()

    def show(self):
        rect = pygame.Rect(self.x_position, self.y_position, self.width, self.height)
        pygame.draw.rect(self.screen, self.colour, rect)
        pygame.display.flip()

    def update(self):
        self.hide()
        self.y_position = pygame.mouse.get_pos()[1]
        if self.y_position < self.width:
            self.y_position = self.width
        if self.y_position > self.game_setup.GAME_HEIGHT - self.height - self.width:
            self.y_position = self.game_setup.GAME_HEIGHT - self.height - self.width
        self.show()
