import pygame
import random
from constants import *
import string, sys
from pathlib import Path
import os


def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

running = True
os.environ["SDL_AUDIODRIVER"] = "pulse"
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock()
counter = 0
pygame.mixer.music.load(resource_path('game_music.mp3'))


def rectangle_draw_locations():
    width = 30
    height = 30
    #pygame.draw.rect(screen,'white', (SCREEN_WIDTH/2-(width/2), SCREEN_HEIGHT/2-(height/2), width, height))
    pygame.draw.rect(screen,'red', (SCREEN_WIDTH/2-(width/2), SCREEN_HEIGHT-height, width, height))
    pygame.draw.rect(screen,'green', (SCREEN_WIDTH-width, SCREEN_HEIGHT/2-(height/2), width, height))
    pygame.draw.rect(screen,'pink', (SCREEN_WIDTH/2-(width/2), 0, width, height))
    pygame.draw.rect(screen,'black', (0, SCREEN_HEIGHT/2-(height/2), width, height))

class Moving_Rectangle(pygame.sprite.Sprite):
    def __init__(self):
        self.width = 50
        self.height = 50
        self.x_location = SCREEN_WIDTH/2-(self.width/2)
        self.y_location = SCREEN_HEIGHT/2-(self.height/2)
        self.speed = 5

    def update(self):
        if pygame.key.get_pressed()[pygame.K_w]:
            self.y_location -= self.speed
        if pygame.key.get_pressed()[pygame.K_a]:
            self.x_location -=self.speed
        if pygame.key.get_pressed()[pygame.K_s]:
            self.y_location += self.speed
        if pygame.key.get_pressed()[pygame.K_d]:
            self.x_location += self.speed
        pygame.draw.rect(screen, 'white', (self.x_location, self.y_location, self.width, self.height))





def main():
    global running, music
    pygame.mixer.music.play(-1)
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                pygame.mixer.music.stop()
        font = pygame.font.Font("PressStart2P-Regular.ttf", 50)
        font2 = pygame.font.Font("PressStart2P-Regular.ttf", 25)
        text = font.render(f"GAME OVER", True, (0, 0, 0))
        text2 = font2.render(f"high score:", True, (0, 0, 0))
        text_rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20))
        text2_rect = text2.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 80))
        pygame.draw.rect(screen,(255,182,34), ((SCREEN_WIDTH/2 - 350, SCREEN_HEIGHT/2 - 200),(700, 400)))
        screen.blit(text, text_rect)
        screen.blit(text2, text2_rect)
        pygame.display.flip()

main()
