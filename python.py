import pygame
import random

pygame.init()

# Layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Coin")

# Warna
WHITE = (255,255,255)
RED = (255,0,0)

PINK = (255,105,180)
SOFT_PINK = (255,220,230)
BLACK = (0,0,0)

clock = pygame.time.Clock()

# Background
def draw_heart(x, y):
    pygame.draw.circle(screen, SOFT_PINK, (x, y), 12)
    pygame.draw.circle(screen, SOFT_PINK, (x+12, y), 12)
    pygame.draw.polygon(screen, SOFT_PINK, [(x-12, y), (x+24, y), (x+6, y+24)])

def draw_background():
    for i in range(0, WIDTH, 90):
        for j in range(0, HEIGHT, 90):
            draw_heart(i, j)

# Class Parent
class GameObject:
    def __init__(self, x, y, w, h, color):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.w, self.h))

# Player
class Player(GameObject):
    def __init__(self):
        super().__init__(300, 550, 140, 20, RED)
        self.speed = 7

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.w:
            self.x += self.speed

#Coin
class Coin(GameObject):
    def __init__(self):
        super().__init__(random.randint(0, WIDTH-20), 0, 20, 20, PINK)
        self.speed = 5

    def fall(self):
        self.y += self.speed

    def reset(self):
        self.y = 0
        self.x = random.randint(0, WIDTH-20)

#collision
def collision(a, b):
    return (a.x < b.x + b.w and
            a.x + a.w > b.x and
            a.y < b.y + b.h and
            a.y + a.h > b.y)

#Game Loop
player = Player()
coin = Coin()

score = 0
miss = 0

font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 60)

running = True
game_over = False

while running:
    screen.fill(WHITE)
    draw_background()  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        keys = pygame.key.get_pressed()
        player.move(keys)
        coin.fall()

        if collision(player, coin):
            score += 1
            coin.reset()

        if coin.y > HEIGHT:
            miss += 1
            coin.reset()

        if miss >= 3:
            game_over = True

        player.draw()
        coin.draw()

        score_text = font.render("Score: " + str(score), True, BLACK)
        miss_text = font.render("Miss: " + str(miss) + "/3", True, RED)

        screen.blit(score_text, (10,10))
        screen.blit(miss_text, (10,50))

    else:
        over_text = big_font.render("GAME OVER", True, RED)
        score_text = font.render("Final Score: " + str(score), True, BLACK)

        screen.blit(over_text, (250, 250))
        screen.blit(score_text, (300, 320))

    pygame.display.update()
    clock.tick(60)

pygame.quit()