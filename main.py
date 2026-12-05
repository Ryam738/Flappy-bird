import pygame
from constants import *
import sys
import random


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Flappy Bird')
clock = pygame.time.Clock()
running = True
fps = clock.tick(60)
bird_image = pygame.image.load('flappy bird - bird.png').convert_alpha()
pipe_image = pygame.image.load('flappy bird - pipe.png').convert_alpha()
gravity = 0.25
jump_strength = -7
counter = 0
key_press = False

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(bird_image, (40, 30))
        self.rectangle = self.image.get_rect(center = (80, SCREEN_HEIGHT/2))
        self.velocity = 0

    def update(self):
        global running
        self.velocity += gravity
        self.rectangle.y += self.velocity
        if self.rectangle.top < 0:
            running = False
            self.rectangle.top = 0
        if self.rectangle.bottom > SCREEN_HEIGHT:
            running = False


    def jump(self):
        self.velocity = jump_strength

class Pipe(pygame.sprite.Sprite):
    def __init__(self):
        self.width = 125
        self.height = random.randrange(200, 400)
        self.x_location = SCREEN_WIDTH
        self.gap = 160
        self.bottom_rect = pygame.Rect(self.x_location, SCREEN_HEIGHT - self.height, self.width, self.height)
        self.top_rect = pygame.Rect(self.x_location, 0, self.width, SCREEN_HEIGHT - self.height - self.gap)
        #self.bottom_image = pygame.transform.scale(pipe_image, (self.width, self.height))
        #self.top_image = pygame.transform.scale(pygame.transform.flip(pipe_image, True, False), (self.width, SCREEN_HEIGHT - self.height - self.gap))


    def update(self):
        self.x_location -= 3
        pygame.draw.rect(screen, 'green', self.bottom_rect)
        pygame.draw.rect(screen, 'green', self.top_rect)
        self.top_rect.x = self.x_location
        self.bottom_rect.x = self.x_location

def start_screen():
    global key_press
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




def main():
    global running
    global counter
    global key_press
    player = Bird()
    pipes = [Pipe()]
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                key_press = True
                player.jump()
        if not key_press:
            start_screen()
            continue
        screen.fill((0, 187, 255))
        player.update()
        screen.blit(player.image, player.rectangle)
        for pipe in pipes:
            pipe.update()
            if pipe.x_location < 0 - pipe.width:
                pipes.remove(pipe)
            if pipe.top_rect.colliderect(player.rectangle) or pipe.bottom_rect.colliderect(player.rectangle):
                sys.exit()
        pygame.display.flip()
        counter += 1
        if counter >= 100:
            pipes.append(Pipe())
            counter = 0
        clock.tick(60)

main()
