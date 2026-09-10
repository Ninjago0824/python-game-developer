import random
import pgzrun
WIDTH=500
HEIGHT=500
bee=Actor("bee.png")
bee.x=250
bee.y=250
flower=Actor("flower.png")
flower.x=169
flower.y=169
score=0
game_over=False
def draw():
    screen.blit("grass",(0,0))
    bee.draw()
    flower.draw()
    if game_over == True:
        screen.fill("red")
def update():
    if keyboard.w:
        bee.y-=5
    if keyboard.s:
        bee.y+=5
    if keyboard.a:
        bee.x-=5
    if keyboard.d:
        bee.x+=5
    if bee.colliderect(flower):
        flower.x=random.randint(50,450)
        flower.y=random.randint (50,450)
pgzrun.go()
