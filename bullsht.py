"""
A small Flappy Bird-style game using Pygame.

Install Pygame:
    python -m pip install pygame

Run:
    python main.py

Controls:
    SPACE / UP / mouse click = flap
    R = restart after game over
    ESC = quit

Physics values are measured in pixels per frame:
    GRAVITY = 0.25       # downward acceleration
    JUMP_STRENGTH = -5.0 # upward starting velocity
"""

import random
import sys
import pygame

pygame.init()

# Window
SCREEN_WIDTH = 480
SCREEN_HEIGHT = 640
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird - Pygame Practice")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont(None, 36)
SMALL_FONT = pygame.font.SysFont(None, 24)

# Game tuning: change these values to experiment.
GRAVITY = 0.25
JUMP_STRENGTH = -5.0
PIPE_GAP = 190
PIPE_SPEED = 2.5
PIPE_WIDTH = 70
PIPE_INTERVAL = 95  # frames between new pipe pairs

SKY = (135, 206, 235)
GREEN = (40, 170, 70)
DARK_GREEN = (20, 120, 45)
YELLOW = (255, 220, 40)
ORANGE = (245, 145, 30)
WHITE = (255, 255, 255)
BLACK = (25, 25, 25)


class Bird:
    def __init__(self):
        self.x = 100
        self.y = SCREEN_HEIGHT / 2
        self.velocity = 0.0
        self.radius = 15

    def jump(self):
        # Set velocity, rather than adding to it, so each flap is consistent.
        self.velocity = JUMP_STRENGTH

    def update(self):
        # Keep position as a FLOAT. pygame.Rect coordinates are integers,
        # so don't use rect.y as the physics variable.
        self.velocity += GRAVITY
        self.y += self.velocity

    def draw(self, surface):
        center = (int(self.x), int(self.y))
        pygame.draw.circle(surface, YELLOW, center, self.radius)
        pygame.draw.circle(surface, BLACK, (int(self.x + 6), int(self.y - 5)), 3)
        pygame.draw.polygon(
            surface, ORANGE,
            [(self.x + 12, self.y), (self.x + 25, self.y + 4),
             (self.x + 12, self.y + 8)]
        )

    def get_rect(self):
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )


class PipePair:
    def __init__(self, x):
        self.x = float(x)
        margin = 90
        self.top_height = random.randint(
            margin, SCREEN_HEIGHT - PIPE_GAP - margin
        )
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self, surface):
        bottom_y = self.top_height + PIPE_GAP

        top_rect = pygame.Rect(int(self.x), 0, PIPE_WIDTH, self.top_height)
        bottom_rect = pygame.Rect(
            int(self.x), bottom_y, PIPE_WIDTH, SCREEN_HEIGHT - bottom_y
        )

        pygame.draw.rect(surface, GREEN, top_rect)
        pygame.draw.rect(surface, GREEN, bottom_rect)
        pygame.draw.rect(surface, DARK_GREEN, top_rect, 4)
        pygame.draw.rect(surface, DARK_GREEN, bottom_rect, 4)

        # Pipe lips
        pygame.draw.rect(
            surface, GREEN,
            (int(self.x - 5), self.top_height - 18, PIPE_WIDTH + 10, 18)
        )
        pygame.draw.rect(
            surface, GREEN,
            (int(self.x - 5), bottom_y, PIPE_WIDTH + 10, 18)
        )

    def collides_with(self, bird_rect):
        bottom_y = self.top_height + PIPE_GAP
        top_rect = pygame.Rect(int(self.x), 0, PIPE_WIDTH, self.top_height)
        bottom_rect = pygame.Rect(
            int(self.x), bottom_y, PIPE_WIDTH, SCREEN_HEIGHT - bottom_y
        )
        return bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect)


def reset_game():
    return Bird(), [], 0, 0, False


bird, pipes, score, frame_count, game_over = reset_game()

while True:
    # Limit to 60 frames per second.
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                if game_over:
                    bird, pipes, score, frame_count, game_over = reset_game()
                else:
                    bird.jump()
            if event.key == pygame.K_r and game_over:
                bird, pipes, score, frame_count, game_over = reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_over:
                bird, pipes, score, frame_count, game_over = reset_game()
            else:
                bird.jump()

    if not game_over:
        frame_count += 1
        bird.update()

        if frame_count % PIPE_INTERVAL == 0:
            pipes.append(PipePair(SCREEN_WIDTH + 10))

        for pipe in pipes:
            pipe.update()

            if not pipe.passed and pipe.x + PIPE_WIDTH < bird.x:
                pipe.passed = True
                score += 1

            if pipe.collides_with(bird.get_rect()):
                game_over = True

        pipes = [pipe for pipe in pipes if pipe.x + PIPE_WIDTH > 0]

        # Ceiling and floor collisions
        if bird.y - bird.radius <= 0 or bird.y + bird.radius >= SCREEN_HEIGHT:
            game_over = True

    # Draw
    screen.fill(SKY)

    # Simple ground strip
    pygame.draw.rect(screen, (220, 195, 120), (0, SCREEN_HEIGHT - 18, SCREEN_WIDTH, 18))

    for pipe in pipes:
        pipe.draw(screen)

    bird.draw(screen)

    score_surface = FONT.render(str(score), True, WHITE)
    screen.blit(score_surface, (SCREEN_WIDTH // 2 - score_surface.get_width() // 2, 30))

    help_surface = SMALL_FONT.render("SPACE / UP / click to flap", True, BLACK)
    screen.blit(help_surface, (12, 12))

    if game_over:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        screen.blit(overlay, (0, 0))

        title = FONT.render("Game Over", True, WHITE)
        restart = SMALL_FONT.render("Press SPACE, click, or R to restart", True, WHITE)
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 260))
        screen.blit(
            restart,
            (SCREEN_WIDTH // 2 - restart.get_width() // 2, 305)
        )

    pygame.display.flip()
