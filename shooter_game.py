from pygame import *
from random import *
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('Shooter Game')
background = transform.scale(image.load("galaxy.jpg"),(win_width, win_height))
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')
run = True
lost = 0
score = 0
clock = time.Clock()
class Gamesprite(sprite.Sprite):
    def __init__(self,player_image, player_x, player_y, player_w, player_h, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image),(player_w,player_h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(Gamesprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png',self.rect.centerx,self.rect.top, 15, 20, 15)
        bullets.add(bullet)
class Enemy(Gamesprite):
    def update (self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(40,win_width - 25)
            self.rect.y = 0
            lost = lost + 1
class Bullet(Gamesprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

player = Player('rocket.png',320,400,60,100,15)
monsters = sprite.Group()
bullets = sprite.Group()
for i in range(5):
    monster = Enemy('ufo.png',randint(0,win_width-25),-40,40,20,randint(2,4))
    monsters.add(monster)
asteroids = sprite.Group()
for i in range(1,4):
    asteroid = Enemy('asteroid.png',randint(80,win_width-80),-40,40,20,randint(1,7))
    asteroids.add(asteroid)

font.init()   
font1 = font.SysFont('Calibri',80)
win = font1.render('YOU WIN!', True, (255,255,255))
lose = font1.render('YOU LOSE!', True, (180,0,0))
style = font.SysFont('Calibri',36)
finish = False
life = 3
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                player.fire()
    if not finish:
        window.blit(background,(0,0))
        player.reset()
        player.update()
        monsters.draw(window)
        monsters.update()
        asteroids.update()
        asteroids.draw(window)
        bullets.draw(window)
        bullets.update()
        text_score = style.render("Score:" + str(score), 1, (255,255,255))
        text_lose = style.render("Missed:" + str(lost), 1, (255,255,255))
        window.blit(text_lose,(10,40))
        window.blit(text_score,(10,5))
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides: 
            score = score + 1
            monster = Enemy('ufo.png',randint(0,win_width-25),-40,40,20,randint(2,4))
            monsters.add(monster)
        if score >20:
            finish = True
            window.blit(win, (300,200))
        if lost > 10 or life <=0:
            finish = True
            window.blit(lose, (300,200))
        if sprite.spritecollide(player, monsters, False) or sprite.spritecollide(player,asteroids,False):
            sprite.spritecollide(player, monsters, True)
            sprite.spritecollide(player, asteroids, True)
            life -=1
        if life == 3:
            life_color = (0,150,0)
        if life == 2:
            life_color = (150,150,0)
        if life == 1:
            life_color = (150,0,0)
        text_life = font1.render(str(life),1,life_color)
        window.blit(text_life, (650,10))
        display.update()
    else:
        finish = False
        lost = 0
        score = 0
        life = 3
        for monster in monsters:
            monster.kill()
        for bullet in bullets:
            bullet.kill()
        for asteroid in asteroids:
            asteroid.kill()
        time.delay(3000)
        for i in range(1, 6):
            monster = Enemy('ufo.png',randint(0,win_width-25),-40,40,20,randint(2,4))
            monsters.add(monster)
        for i in range(1, 4):
            asteroid = Enemy('asteroid.png',randint(80,win_width-80),-40,80,50,randint(1,7))
            asteroids.add(asteroid)
    time.delay(50)
