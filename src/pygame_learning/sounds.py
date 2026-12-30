"""Sound effects, generated in code so there are no audio files to load."""

import math
from array import array

import pygame
from loguru import logger

SAMPLE_RATE = 44100
VOLUME = 0.25

# Pitches are in hertz
WALL_PITCH = 220
PADDLE_PITCH = 440
LOST_BALL_PITCHES = (165, 110)
GAME_OVER_PITCHES = (330, 110)

# The paddle sound goes up a semitone each time the ball speeds up, to an octave
MAX_PADDLE_STEPS = 12


def make_tone(
    start_pitch: float, end_pitch: float, seconds: float, sharp: bool = False
) -> pygame.mixer.Sound:
    """A fading tone that slides from one pitch to the other."""
    count = int(SAMPLE_RATE * seconds)
    fade_in = SAMPLE_RATE * 0.002  # avoids a click at the start
    samples = array("h")
    phase = 0.0
    for i in range(count):
        progress = i / count
        loudness = min(i / fade_in, 1) * (1 - progress) ** 2
        wave = math.sin(phase)
        if sharp:
            wave += math.sin(3 * phase) / 3 + math.sin(5 * phase) / 5
        samples.append(int(32767 * VOLUME * loudness * wave))
        pitch = start_pitch + (end_pitch - start_pitch) * progress
        phase += 2 * math.pi * pitch / SAMPLE_RATE
    return pygame.mixer.Sound(buffer=samples)


class Sounds:
    def __init__(self) -> None:
        self.muted = False
        self.available = self.open_mixer()
        if self.available:
            self.wall = make_tone(WALL_PITCH, WALL_PITCH, 0.06)
            pitches = [
                PADDLE_PITCH * 2 ** (step / 12) for step in range(MAX_PADDLE_STEPS + 1)
            ]
            self.paddle = [make_tone(pitch, pitch, 0.09) for pitch in pitches]
            self.edge_shot = [
                make_tone(pitch, pitch, 0.09, sharp=True) for pitch in pitches
            ]
            self.lost_ball = make_tone(*LOST_BALL_PITCHES, 0.2)
            self.game_over = make_tone(*GAME_OVER_PITCHES, 0.5)

    def open_mixer(self) -> bool:
        # pygame.init() has already opened it in stereo, but the tones are mono
        pygame.mixer.quit()
        try:
            # A small buffer keeps sounds in time with the ball
            pygame.mixer.init(SAMPLE_RATE, -16, 1, buffer=512, allowedchanges=0)
        except pygame.error as error:
            logger.warning(f"Playing without sound: {error}")
            return False
        return True

    def toggle_mute(self) -> None:
        self.muted = not self.muted
        if self.muted and self.available:
            pygame.mixer.stop()

    def play_wall(self) -> None:
        if self.available and not self.muted:
            self.wall.play()

    def play_paddle(self, speed_ups: int, edge_shot: bool) -> None:
        if self.available and not self.muted:
            tones = self.edge_shot if edge_shot else self.paddle
            tones[min(speed_ups, MAX_PADDLE_STEPS)].play()

    def play_lost_ball(self) -> None:
        if self.available and not self.muted:
            self.lost_ball.play()

    def play_game_over(self) -> None:
        if self.available and not self.muted:
            self.game_over.play()
