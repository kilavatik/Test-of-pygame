import pygame
import random
import time
width = 365
heidth = 365
fps = 60
player_img = pygame.image.load("Player.png")
speed = 10
score = 0
mas = ["TNT.png", "Apple.png", "Starchik.png"]
HP = "♥ ♥ ♥"
HPScroe = 3
standartSpeed = 7
class Vilian(pygame.sprite.Sprite):
   def __init__(self, item):
       self.speed = standartSpeed
       self.item = item
       self.scorePlus = 1
       pygame.sprite.Sprite.__init__(self)
       self.image = pygame.image.load("Apple.png")
       self.rect = self.image.get_rect()
       self.rect.center = (180, 0)
   def update(self):
       self.rect.y += self.speed
       self.speed = standartSpeed
       self.scorePlus = 1
       if self.rect.y > heidth:
           self.rect.center = (random.randint(20,345), 0)
           self.item = random.choice(mas)

class Player(pygame.sprite.Sprite):
    def __init__(self, center):
        self.center = center
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((100,20))
        self.image.fill("White")
        self.rect = self.image.get_rect()
        self.rect.center = center

    def update(self):
        if self.rect.x > width-100:
            self.rect.x -= speed
        elif self.rect.x < 0:
            self.rect.x += speed

pygame.init()
pygame.mixer.init()
pygame.time.set_timer(pygame.USEREVENT, 10000)
screen = pygame.display.set_mode((width, heidth))
pygame.display.set_caption("Catch this")
clock = pygame.time.Clock()
all_sprites = pygame.sprite.Group()
player = Player((185,365))
vilian = Vilian(random.choice(mas))
if vilian.item == "TNT.png":
    vilian.scorePlus = -1
    vilian.speed = standartSpeed
    vilian.image = pygame.image.load("TNT.png")
elif vilian.item == "Starchik.png":
    vilian.scorePlus = 3
    vilian.speed = standartSpeed + 2
    vilian.image = pygame.image.load("Starchik.png")
elif vilian.item == "Apple.png":
    vilian.scorePlus = 1
    vilian.speed = standartSpeed
    vilian.image = pygame.image.load("Apple.png")
all_sprites.add(vilian)
all_sprites.add(player)
font = pygame.font.SysFont("Arial",20)
def message(msg, color, x, y):
    text = font.render(msg, True, color)
    screen.blit(text, (x, y))

HIScroe = 0
with open("HIScore.txt", "r") as File:
    HIScroe = int(File.readline())

running = True
while running:
    clock.tick(fps)
    screen.fill("Black")
    if HPScroe == 0:
        running = False
    message(f"BestScore: {HIScroe}", "Gold", 0, 0)
    message(f"Score: {score}", "Gold", 0, 20)
    message(HP, "Red", width-50, 0)
    playerX1 = (player.rect.x, 0)
    playerX2 = (player.rect.x+101, 0)
    if vilian.item == "TNT.png":
        vilian.scorePlus = -1
        vilian.speed = standartSpeed
        vilian.image = pygame.image.load("TNT.png")
    elif vilian.item == "Starchik.png":
        vilian.scorePlus = 3
        vilian.speed = standartSpeed + 2
        vilian.image = pygame.image.load("Starchik.png")
    elif vilian.item == "Apple.png":
        vilian.scorePlus = 1
        vilian.speed = standartSpeed
        vilian.image = pygame.image.load("Apple.png")
    if (vilian.rect.center > playerX1 and vilian.rect.center < playerX2) and vilian.rect.y >=heidth-standartSpeed:
        score+=vilian.scorePlus
        if vilian.item == "TNT.png":
            HP = HP.replace('♥','', 1)
            HPScroe -= 1
        vilian.item=random.choice(mas)
    elif vilian.rect.y >=360:
        vilian.item = random.choice(mas)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        player.rect.x += speed
    if keys[pygame.K_LEFT]:
        player.rect.x -= speed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break
        elif event.type == pygame.USEREVENT:
            standartSpeed+=1
    all_sprites.update()
    all_sprites.draw(screen)
    pygame.display.flip()
if score>HIScroe:
    HIScroe=score
with open("HIScore.txt", "w") as File:
    File.write(str(HIScroe))
pygame.quit()