import pgzrun
import random
WIDTH=500
HEIGHT=500
aliens=Actor("flyingalien")
aliens.x=250
aliens.y=250
def draw():
    screen.fill("midnight blue")
    aliens.draw()
def on_mouse_down(pos):
    if aliens.collidepoint(pos):
        aliens.x=random.randint(50,450)
        aliens.y=random.randint(50,450)
pgzrun.go()
