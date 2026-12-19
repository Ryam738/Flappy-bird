import pygame
from constants import *
import sys
import random
import string
from pathlib import Path
import os

os.environ["SDL_AUDIODRIVER"] = "pulse"
os.environ["PULSE_LATENCY_MSEC"] = "30"
pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.init()

def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Flappy Bird')
clock = pygame.time.Clock()
running = True
bird_image = pygame.image.load(str(resource_path("flappy bird - bird.png"))).convert_alpha()
counter = 0
score = 0
key_press = False
game_end = False
keys = pygame.key.get_pressed()
letters = list(string.ascii_uppercase)
pygame.mixer.music.load(resource_path('game_music.mp3'))
font = pygame.font.Font(resource_path("PressStart2P-Regular.ttf"), 50)
font2 = pygame.font.Font(resource_path("PressStart2P-Regular.ttf"), 20)
font3 = pygame.font.Font(resource_path("PressStart2P-Regular.ttf"), 70)
font4 = pygame.font.Font(resource_path("PressStart2P-Regular.ttf"), 25)
font5 = pygame.font.Font(resource_path("PressStart2P-Regular.ttf"), 80)


class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(bird_image, (40, 30))
        self.rectangle = self.image.get_rect(center = (bird_x_loc, SCREEN_HEIGHT/2))
        self.velocity = 0

    def update(self):
        global running, game_end
        self.velocity += gravity
        self.rectangle.y += self.velocity
        if self.rectangle.top < 0:
            pygame.mixer.music.stop()
            game_end = True
            self.rectangle.top = 0
        if self.rectangle.bottom > SCREEN_HEIGHT:
            pygame.mixer.music.stop()
            game_end = True


    def jump(self):
        self.velocity = jump_strength

class Pipe(pygame.sprite.Sprite):
    def __init__(self):
        self.width = 125
        self.height = random.randrange(200, 400)
        self.x_location = SCREEN_WIDTH
        self.gap = gap
        self.bottom_rect = pygame.Rect(self.x_location, SCREEN_HEIGHT - self.height, self.width, self.height)
        self.top_rect = pygame.Rect(self.x_location, 0, self.width, SCREEN_HEIGHT - self.height - self.gap)
        self.past_bird = False
        self.color = (random.randint(95, 130),random.randint(120, 225),random.randint(40, 75))
        #self.bottom_image = pygame.transform.scale(pipe_image, (self.width, self.height))
        #self.top_image = pygame.transform.scale(pygame.transform.flip(pipe_image, True, False), (self.width, SCREEN_HEIGHT - self.height - self.gap))


    def update(self):
        self.x_location -= 3
        self.bottom_rect.x = self.x_location
        self.top_rect.x = self.x_location
        pygame.draw.rect(screen, self.color, self.bottom_rect)
        pygame.draw.rect(screen, self.color, self.top_rect)

def start_screen():
    global font, font2
    screen.fill((0, 187, 255))
    text = font.render(f"Flappy Bird", True, (0, 0, 0))
    text2 = font2.render(f"press Enter to play", True, (0, 0, 0))
    text_rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
    text2_rect = text2.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100))
    screen.blit(text, text_rect)
    screen.blit(text2, text2_rect)
    pygame.display.flip()

def game_over_screen():
    global font3, font4
    pygame.mixer.stop()
    text = font3.render(f"GAME OVER", True, (0, 0, 0))
    text2 = font4.render(f"score: {score}", True, (0, 0, 0))
    text3 = font4.render(f"press Enter to play again", True, (0, 0, 0))
    text_rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 30))
    text2_rect = text2.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 60))
    text3_rect = text3.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 110))
    pygame.draw.rect(screen,(255,182,34), ((SCREEN_WIDTH/2 - 350, SCREEN_HEIGHT/2 - 200),(700, 400)))
    screen.blit(text, text_rect)
    screen.blit(text2, text2_rect)
    screen.blit(text3, text3_rect)
    pygame.display.flip()

def game_loop():
    global running
    global counter
    global key_press
    global score
    global game_end
    global letters
    pygame.mixer.music.play(-1)
    player = Bird()
    pipes = []
    score = 0
    player.jump()
    letter = random.choice(letters)
    text = font5.render(f"{letter}", True, (0, 0, 0))
    text_rect = text.get_rect(center=(SCREEN_WIDTH/2,120))
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                key_name = pygame.key.name(event.key)
                if key_name == letter.lower():
                    player.jump()
                    letter = random.choice(letters)
                    text = font5.render(f"{letter}", False, (0, 0, 0))
                    text_rect = text.get_rect(center=(random.randint(50, SCREEN_WIDTH - 50),random.randint(120, SCREEN_HEIGHT-120)))
        screen.fill((0, 187, 255))
        player.update()
        screen.blit(player.image, player.rectangle)
        pipes = [pipe for pipe in pipes if pipe.x_location >= -pipe.width]
        for pipe in pipes:
            pipe.update()
            if pipe.top_rect.colliderect(player.rectangle) or pipe.bottom_rect.colliderect(player.rectangle):
                pygame.mixer.music.stop()
                game_end = True
            if pipe.x_location <= 80 and pipe.past_bird == False:
                pipe.past_bird = True
                score += 1
        screen.blit(text, text_rect)
        pygame.display.flip()
        if game_end:
            pygame.mixer.music.stop()
            break
        counter += 1
        if counter >= between:
            pipes.append(Pipe())
            counter = 0
        clock.tick(60)

def main():
    global key_press, running, game_end, keys
    restart = False
    while key_press == False:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    key_press = True
        start_screen()
        clock.tick(40)
    while True:
        restart = False
        key_press = False
        game_loop()
        while restart == False:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        restart = True
                        game_end = False
            game_over_screen()
            clock.tick(40)

main()
