import pgzrun
import random

#Screen dimensions
WIDTH = 1200
HEIGHT = 600

#defining the colors
WHITE = (255,255,255)
BLUE = (0,0,255)

#creating the game
ship = Actor("galaga game 1")
bug = Actor("galaga game 3")

#Ship positioning
ship.pos = (WIDTH//2, HEIGHT-60)
ship.pos = (600,540)

#setting the movement speed
speed = 5
bullets = []
enemies = []

enemies.append(Actor("galaga game 3"))
enemies[-1].x = 10
enemies[-1].y = -100

score = 0
def displayScore():
    screen.draw.text(str(score),(50,30))
#function for firing bullets 
def on_key_down(key):
    if key == key.SPACE:
        bullets.append(Actor("bullet"))
        bullets[-1].x = ship.x
        bullets[-1].y = ship.y - 50