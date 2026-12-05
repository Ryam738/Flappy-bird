import pygame
import random
from constants import *

running = True
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.init()
clock = pygame.time.Clock()
counter = 0
pipe_image = pygame.image.load('flappy bird - pipe.png').convert_alpha()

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
    global running
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((0, 187, 255))
        font = pygame.font.Font("PressStart2P-Regular.ttf", 50)
        font2 = pygame.font.Font("PressStart2P-Regular.ttf", 20)
        text = font.render(f"Flappy Bird", True, (0, 0, 0))
        text2 = font2.render(f"press any key to play", True, (0, 0, 0))
        text_rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
        text2_rect = text2.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100))
        screen.blit(text, text_rect)
        screen.blit(text2, text2_rect)
        pygame.display.flip()
        clock.tick(60)


main()
