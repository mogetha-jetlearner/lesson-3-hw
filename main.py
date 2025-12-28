import pgzrun
from random import randint

TITLE = "GOAL"
WIDTH = 500
HEIGHT = 500
message = ""
alien = Actor('football2.png')

def draw():
    screen.clear()
    screen.fill(color = (0, 0, 128))

    alien.draw()
    screen.draw.text(message, center = (400, 10), fontsize= 30)
    
def place_alien():
    alien.x = randint(50, WIDTH-50)
    alien.y = randint(50, WIDTH-50)

def on_mouse_down(pos):
    global message
    if alien.collidepoint(pos):
        message = "Goal"
        place_alien()
    else:
        message = "Miss"

place_alien()
pgzrun.go()