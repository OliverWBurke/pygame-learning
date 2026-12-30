"""The ball: movement, wall bounces and paddle collisions."""

import math
import random
from typing import TYPE_CHECKING

import pygame
from loguru import logger

if TYPE_CHECKING:
    from pygame_learning.game import Game
    from pygame_learning.paddle import Paddle

# Speeds are in pixels per second
START_SPEED = 392
SPEED_UP = 56
HITS_PER_SPEED_UP = 3

# Angles are in degrees, where 0 is flat
MAX_BOUNCE_ANGLE = 50  # from the very edge of the paddle
MIN_SERVE_ANGLE = 20
MAX_SERVE_ANGLE = 45

# Hits at least this far from the middle of the paddle count as edge shots, where
# 1 is the very edge
EDGE_SHOT = 0.6

# How long the glow from an edge shot takes to fade
GLOW_SECONDS = 2


class Ball:
    def __init__(
        self,
        game_setup: "Game",
        x_position: float | None = None,
        y_position: float | None = None,
        random_pos: bool = False,
        speed: float = START_SPEED,
        radius: int = 10,
        heading_right: bool = False,
    ) -> None:
        self.game_setup = game_setup
        self.screen = game_setup.screen
        self.radius = radius
        self.set_position(x_position, y_position, random_pos)
        self.speed = speed
        self.serve(heading_right)
        self.hits = 0
        self.missed = False
        self.colour = game_setup.colour
        self.bg_colour = game_setup.bg_colour
        self.glow = 0.0  # from 0 for none to 1 for full
        self.border_and_ball_width = self.game_setup.BORDER_WIDTH + self.radius
        self.paddle_edge = self.game_setup.SCREEN_WIDTH - self.border_and_ball_width
        self.show()

    def set_position(
        self,
        x_position: float | None,
        y_position: float | None,
        random_pos: bool = False,
    ) -> None:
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

    def serve(self, heading_right: bool) -> None:
        angle = random.uniform(MIN_SERVE_ANGLE, MAX_SERVE_ANGLE)
        self.launch(random.choice((-angle, angle)), heading_right)

    def launch(self, angle: float, heading_right: bool = False) -> None:
        """Send the ball away from a wall or the paddle. Positive angles go down."""
        self.x_velocity = self.speed * math.cos(math.radians(angle))
        if not heading_right:
            self.x_velocity = -self.x_velocity
        self.y_velocity = self.speed * math.sin(math.radians(angle))

    def get_coordinates(self) -> tuple[int, int]:
        return round(self.x_position), round(self.y_position)

    def bounce_off_borders(self) -> None:
        # Put the ball back at the edge and point it away from the wall, so it
        # can't bounce twice when one frame is shorter than the last
        near_edge = self.border_and_ball_width
        bottom_edge = self.game_setup.GAME_HEIGHT - self.border_and_ball_width
        bounced = False
        if self.x_position <= near_edge and self.x_velocity < 0:
            bounced = True
            self.x_position = near_edge
            self.x_velocity = abs(self.x_velocity)
        if self.y_position <= near_edge and self.y_velocity < 0:
            bounced = True
            self.y_position = near_edge
            self.y_velocity = abs(self.y_velocity)
        elif self.y_position >= bottom_edge and self.y_velocity > 0:
            bounced = True
            self.y_position = bottom_edge
            self.y_velocity = -abs(self.y_velocity)
        if bounced:
            self.game_setup.sounds.play_wall()

    def show(self) -> None:
        colour = self.colour.lerp(self.game_setup.edge_shot_colour, self.glow)
        pygame.draw.circle(self.screen, colour, self.get_coordinates(), self.radius)

    def hide(self) -> None:
        pygame.draw.circle(
            self.screen, self.bg_colour, self.get_coordinates(), self.radius
        )

    def move(self, dt: float) -> None:
        self.glow = max(0, self.glow - dt / GLOW_SECONDS)
        self.x_position = self.x_position + self.x_velocity * dt
        self.y_position = self.y_position + self.y_velocity * dt
        self.bounce_off_borders()
        if not self.missed:
            self.x_position = min(self.x_position, self.paddle_edge)

    def is_off_screen(self) -> bool:
        return self.x_position - self.radius > self.game_setup.SCREEN_WIDTH

    def get_hit_offset(self, paddle_top: float, paddle_bottom: float) -> float:
        """Where the ball hit: 0 is the middle of the paddle, -1 and 1 its edges."""
        middle = (paddle_top + paddle_bottom) / 2
        furthest_hit = (paddle_bottom - paddle_top) / 2 + self.radius
        return (self.y_position - middle) / furthest_hit

    def check_paddle(self, paddle: "Paddle") -> None:
        # A ball moving away has already been hit
        if self.missed or self.x_position < self.paddle_edge or self.x_velocity < 0:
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
                offset = self.get_hit_offset(paddle_top, paddle_bottom)
                edge_shot = abs(offset) >= EDGE_SHOT
                self.hits += 1
                self.game_setup.add_hit(edge_shot)
                if self.hits % HITS_PER_SPEED_UP == 0:
                    self.speed += SPEED_UP
                self.launch(offset * MAX_BOUNCE_ANGLE)
                self.glow = paddle.glow = abs(offset)
                self.game_setup.sounds.play_paddle(
                    self.hits // HITS_PER_SPEED_UP, edge_shot
                )
            else:
                logger.info("Missed")
                self.missed = True
                self.game_setup.lose_ball()
