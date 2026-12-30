"""Game state, scoring and screen drawing."""

from typing import Literal

import pygame

from pygame_learning.ball import Ball
from pygame_learning.paddle import Paddle
from pygame_learning.sounds import Sounds
from pygame_learning.top_score import save_top_score

# Edge shots in a row earn 2, 3, 4 and then 5 points
MAX_STREAK_BONUS = 4


class Game:
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 500
    SCORE_HEIGHT = 25
    GAME_HEIGHT = 475
    BORDER_WIDTH = 10

    def __init__(self, sounds: Sounds, top_score: int = 0) -> None:
        self.sounds = sounds
        self.colour = pygame.Color("White")
        self.bg_colour = pygame.Color("Black")
        self.edge_shot_colour = pygame.Color(255, 160, 0)
        self.status: Literal["playing", "game over"] = "playing"
        self.score = 0
        self.hits = 0
        self.streak = 0  # edge shots in a row
        self.top_score = top_score
        self.screen = self.get_screen()
        self.display_score()
        self.display_top_score()
        self.draw_borders()
        self.paddle = Paddle(self)
        self.balls: list[Ball] = [Ball(self)]

    def get_screen(self) -> pygame.Surface:
        return pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))

    def add_hit(self, edge_shot: bool) -> None:
        self.hits += 1
        self.streak = self.streak + 1 if edge_shot else 0
        self.score += self.get_hit_points()
        self.display_score()

    def get_hit_points(self) -> int:
        return 1 + min(self.streak, MAX_STREAK_BONUS)

    def record_top_score(self) -> bool:
        """Save the score if it's a new best, and say whether it was."""
        if self.score <= self.top_score:
            return False
        self.top_score = self.score
        save_top_score(self.top_score)
        self.display_top_score()
        return True

    def display_score(self) -> None:
        # Clear the old score first, leaving the top score on the right alone
        score_area = pygame.Rect(
            0, self.GAME_HEIGHT, self.SCREEN_WIDTH // 2, self.SCORE_HEIGHT
        )
        pygame.draw.rect(self.screen, self.bg_colour, score_area)

        font = pygame.font.SysFont(None, 24)

        text = font.render(f"Score: {self.score}", True, self.colour)
        font_height = text.get_height()

        self.screen.blit(
            text,
            (
                10,
                self.GAME_HEIGHT + (self.SCORE_HEIGHT - font_height) / 2,
            ),
        )

        if self.streak:
            streak_text = font.render(
                f"x{self.get_hit_points()}", True, self.edge_shot_colour
            )
            self.screen.blit(
                streak_text,
                (
                    10 + text.get_width() + 10,
                    self.GAME_HEIGHT + (self.SCORE_HEIGHT - font_height) / 2,
                ),
            )

    def display_top_score(self) -> None:
        # Clear the old top score first, leaving the score on the left alone
        top_score_area = pygame.Rect(
            self.SCREEN_WIDTH // 2,
            self.GAME_HEIGHT,
            self.SCREEN_WIDTH // 2,
            self.SCORE_HEIGHT,
        )
        pygame.draw.rect(self.screen, self.bg_colour, top_score_area)

        font = pygame.font.SysFont(None, 24)

        text = font.render(f"Top Score: {self.top_score}", True, self.colour)
        font_height = text.get_height()
        font_width = text.get_width()
        self.screen.blit(
            text,
            (
                self.SCREEN_WIDTH - font_width - 10,
                self.GAME_HEIGHT + (self.SCORE_HEIGHT - font_height) / 2,
            ),
        )

    def draw_borders(self) -> None:
        borders = [
            ((0, 0), (self.SCREEN_WIDTH, self.BORDER_WIDTH)),
            ((0, 0), (self.BORDER_WIDTH, self.GAME_HEIGHT)),
            (
                (0, self.GAME_HEIGHT - self.BORDER_WIDTH),
                (self.SCREEN_WIDTH, self.BORDER_WIDTH),
            ),
        ]

        for border in borders:
            pygame.draw.rect(self.screen, self.colour, pygame.Rect(border))

    def update(self, dt: float) -> None:
        for ball in self.balls:
            ball.update(dt)
            self.paddle.update(dt)
            ball.check_paddle(self.paddle)

    def game_over(self) -> None:
        self.status = "game over"
        self.sounds.play_game_over()
        margin = 50
        font = pygame.font.SysFont(None, 24)
        lines = [font.render("Game Over!", True, pygame.Color("RED"))]
        if self.record_top_score():
            lines.append(font.render("New top score!", True, self.edge_shot_colour))

        line_gap = 8
        text_width = max(line.get_width() for line in lines)
        text_height = sum(line.get_height() for line in lines)
        text_height += line_gap * (len(lines) - 1)
        y_position = self.GAME_HEIGHT / 2 - text_height / 2
        for line in lines:
            x_position = self.SCREEN_WIDTH / 2 - line.get_width() / 2
            self.screen.blit(line, (x_position, y_position))
            y_position += line.get_height() + line_gap

        box_width = text_width + margin + self.BORDER_WIDTH
        box_height = text_height + margin + self.BORDER_WIDTH
        game_over_rect = pygame.Rect(
            (
                (self.SCREEN_WIDTH / 2 - box_width / 2),
                (self.GAME_HEIGHT / 2) - (box_height / 2),
            ),
            (box_width, box_height),
        )
        pygame.draw.rect(
            self.screen,
            self.colour,
            game_over_rect,
            self.BORDER_WIDTH,
        )
