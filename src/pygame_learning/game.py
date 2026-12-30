"""Game state, scoring and screen drawing."""

import pygame

from pygame_learning.ball import Ball
from pygame_learning.paddle import Paddle


class Game:
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 500
    SCORE_HEIGHT = 25
    GAME_HEIGHT = 475
    BORDER_WIDTH = 10

    def __init__(self, sounds, top_score=0):
        self.sounds = sounds
        self.colour = pygame.Color("White")
        self.bg_colour = pygame.Color("Black")
        self.edge_shot_colour = pygame.Color(255, 160, 0)
        self.status = "playing"
        self.score = 0
        self.top_score = top_score
        self.screen = self.get_screen()
        self.display_score()
        self.display_top_score()
        self.draw_borders()
        self.paddle = Paddle(self)
        self.balls = []
        self.balls.append(Ball(self))

    def get_screen(self):
        return pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))

    def add_score(self):
        self.score += 1
        self.display_score()

    def display_score(self):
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

    def display_top_score(self):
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

    def draw_borders(self):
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

    def update(self, dt):
        for ball in self.balls:
            ball.update(dt)
            self.paddle.update(dt)
            ball.check_paddle(self.paddle)

    def game_over(self):
        self.status = "game over"
        self.sounds.play_game_over()
        margin = 50
        font = pygame.font.SysFont(None, 24)
        text = font.render("Game Over!", True, pygame.Color("RED"))
        text_height = text.get_height()
        text_width = text.get_width()
        self.screen.blit(
            text,
            (
                (self.SCREEN_WIDTH / 2 - text_width / 2),
                (self.GAME_HEIGHT / 2) - (text_height / 2),
            ),
        )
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
