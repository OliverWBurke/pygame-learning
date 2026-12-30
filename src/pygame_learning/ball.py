"""The ball: movement, wall bounces and paddle collisions."""

import math
import random

import pygame
from loguru import logger

# Added to the ball's speed every 3 points, in pixels per second
SPEED_UP = 40


class Ball:
    """A ball whose velocity is in pixels per second."""

    def __init__(
        self,
        game_setup,
        x_position=None,
        y_position=None,
        random_pos=False,
        x_velocity=200,
        y_velocity=200,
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
        self.paddle_edge = self.game_setup.SCREEN_WIDTH - self.border_and_ball_width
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
        return round(self.x_position), round(self.y_position)

    def bounce_off_borders(self):
        # Put the ball back at the edge and point it away from the wall, so it
        # can't bounce twice when one frame is shorter than the last
        near_edge = self.border_and_ball_width
        bottom_edge = self.game_setup.GAME_HEIGHT - self.border_and_ball_width
        if self.x_position <= near_edge:
            self.x_position = near_edge
            self.x_velocity = abs(self.x_velocity)
        if self.y_position <= near_edge:
            self.y_position = near_edge
            self.y_velocity = abs(self.y_velocity)
        elif self.y_position >= bottom_edge:
            self.y_position = bottom_edge
            self.y_velocity = -abs(self.y_velocity)

    def show(self):
        pygame.draw.circle(
            self.screen, self.colour, self.get_coordinates(), self.radius
        )

    def hide(self):
        pygame.draw.circle(
            self.screen, self.bg_colour, self.get_coordinates(), self.radius
        )

    def update(self, dt):
        self.hide()
        self.x_position = self.x_position + self.x_velocity * dt
        self.y_position = self.y_position + self.y_velocity * dt
        self.bounce_off_borders()
        self.x_position = min(self.x_position, self.paddle_edge)
        self.show()

    def check_paddle(self, paddle):
        # A ball moving away has already been hit
        if self.x_position < self.paddle_edge or self.x_velocity < 0:
            logger.debug("ball in play")
        else:
            logger.info("Ball at end")
            paddle_top, paddle_bottom = paddle.get_position()
            if (
                paddle_top - self.radius
                <= self.y_position
                < paddle_bottom + self.radius
            ):
                self.x_velocity = self.x_velocity * -1
                logger.info("Hit - Add Score")
                self.game_setup.add_score()
                if self.game_setup.score % 3 == 0:
                    self.x_velocity += math.copysign(SPEED_UP, self.x_velocity)
                    self.y_velocity += math.copysign(SPEED_UP, self.y_velocity)
            else:
                logger.info("Missed - Game Over")
                self.game_setup.game_over()
