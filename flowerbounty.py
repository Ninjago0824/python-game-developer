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
    screen.draw.text(str(score),(250,250))
    if game_over == True:
        screen.fill("black")
        screen.draw.text("GaMe ovEr",(50,50))
        screen.draw.text("score:"+str(score),(250,250),fontsize=40)
def update():
    global score
    if keyboard.w:
        bee.y-=8
    if keyboard.s:
        bee.y+=8
    if keyboard.a:
        bee.x-=8
    if keyboard.d:
        bee.x+=8
    if bee.colliderect(flower):
        flower.x=random.randint(50,450)
        flower.y=random.randint (50,450)
        score= score+1  
def OvEr():
  global game_over 
  game_over = True
clock.schedule(OvEr,10) 
pgzrun.go()

