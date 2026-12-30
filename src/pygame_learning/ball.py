"""The ball: movement, wall bounces and paddle collisions."""

import math
import random

import pygame
from loguru import logger

# Speeds are in pixels per second
START_SPEED = 280
SPEED_UP = 56  # added every 3 points

# Angles are in degrees, where 0 is flat
MAX_BOUNCE_ANGLE = 50  # from the very edge of the paddle
MIN_SERVE_ANGLE = 20
MAX_SERVE_ANGLE = 45


class Ball:
    def __init__(
        self,
        game_setup,
        x_position=None,
        y_position=None,
        random_pos=False,
        speed=START_SPEED,
        radius=10,
    ):
        self.game_setup = game_setup
        self.screen = game_setup.screen
        self.radius = radius
        self.set_position(x_position, y_position, random_pos)
        self.speed = speed
        self.serve()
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

    def serve(self):
        angle = random.uniform(MIN_SERVE_ANGLE, MAX_SERVE_ANGLE)
        self.launch(random.choice((-angle, angle)))

    def launch(self, angle):
        """Send the ball left, away from the paddle. Positive angles go down."""
        self.x_velocity = -self.speed * math.cos(math.radians(angle))
        self.y_velocity = self.speed * math.sin(math.radians(angle))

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

    def get_bounce_angle(self, paddle_top, paddle_bottom):
        """Flat from the middle of the paddle, steeper towards its edges."""
        middle = (paddle_top + paddle_bottom) / 2
        furthest_hit = (paddle_bottom - paddle_top) / 2 + self.radius
        return MAX_BOUNCE_ANGLE * (self.y_position - middle) / furthest_hit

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
                logger.info("Hit - Add Score")
                self.game_setup.add_score()
                if self.game_setup.score % 3 == 0:
                    self.speed += SPEED_UP
                self.launch(self.get_bounce_angle(paddle_top, paddle_bottom))
            else:
                logger.info("Missed - Game Over")
                self.game_setup.game_over()
