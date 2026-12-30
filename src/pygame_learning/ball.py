"""The ball: movement, wall bounces and paddle collisions."""

import random

import pygame
from loguru import logger


class Ball:
    def __init__(
        self,
        game_setup,
        x_position=None,
        y_position=None,
        random_pos=False,
        x_velocity=10,
        y_velocity=10,
        radius=10,
    ):
        self.game_setup = game_setup
        self.screen = game_setup.screen
        self.radius = radius
        self.set_position(x_position, y_position, random_pos)
        self.x_velocity = -x_velocity
        self.y_velocity = -y_velocity
        self.colour = game_setup.colour
        self.bg_colour = game_setup.bg_colour
        self.border_and_ball_width = self.game_setup.BORDER_WIDTH + self.radius
        self.show()

    def set_position(self, x_position, y_position, random_pos=False):

        if x_position and y_position:
            self.x_position = x_position
            self.y_position = y_position
        elif random_pos:
            self.x_position = (
                random.randrange(self.game_setup.SCREEN_WIDTH)
                - self.radius
                - self.game_setup.BORDER_WIDTH
            )
            self.y_position = random.randrange(
                self.game_setup.BORDER_WIDTH + self.radius,
                self.game_setup.SCREEN_HEIGHT - self.game_setup.BORDER_WIDTH,
            )
        else:
            logger.debug(
                "Position parameters not provided, putting ball in default position"
            )
            self.x_position = (
                self.game_setup.SCREEN_WIDTH
                - self.radius
                - self.game_setup.BORDER_WIDTH
            )
            self.y_position = int(self.game_setup.GAME_HEIGHT / 2) + 5

    def get_coordinates(self):
        return self.x_position, self.y_position

    def touching_border(self):
        touching = False
        if self.x_position <= self.border_and_ball_width:
            self.x_velocity = self.x_velocity * -1
            touching = True
        if (
            self.y_position <= self.border_and_ball_width
            or self.y_position
            >= self.game_setup.GAME_HEIGHT - self.border_and_ball_width
        ):
            self.y_velocity = self.y_velocity * -1
            touching = True
        if touching:
            self.game_setup.draw_borders()

    def show(self):
        pygame.draw.circle(
            self.screen, self.colour, self.get_coordinates(), self.radius
        )
        pygame.display.flip()

    def hide(self):
        pygame.draw.circle(
            self.screen, self.bg_colour, self.get_coordinates(), self.radius
        )
        pygame.display.flip()

    def update(self):
        self.hide()
        self.touching_border()
        self.x_position = self.x_position + self.x_velocity
        self.y_position = self.y_position + self.y_velocity
        self.show()

    def check_paddle(self, paddle):
        if self.x_position < self.screen.get_width() - self.border_and_ball_width:
            logger.debug("ball in play")
        else:
            logger.info("Ball at end")
            paddle_top, paddle_bottom = paddle.get_position()
            if self.y_position in range(
                paddle_top - self.radius, paddle_bottom + self.radius
            ):
                self.x_velocity = self.x_velocity * -1
                logger.info("Hit - Add Score")
                self.game_setup.add_score()
                if self.game_setup.score % 3 == 0:
                    self.x_velocity += 2 * int(self.x_velocity / abs(self.x_velocity))
                    self.y_velocity += 2 * int(self.y_velocity / abs(self.y_velocity))
            else:
                logger.info("Missed - Game Over")
                self.game_setup.game_over()
