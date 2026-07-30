import pgzrun
WIDTH=500
HEIGHT=500
def draw():
    screen.fill("light blue")
    w=500
    h=100
    for i in range(1000):
        r1=Rect((0,0),(w,h))
        r1.center=250,250
        screen.draw.rect(r1,"light pink")
        w=w-10
        h=h+10
pgzrun.go()

