import pgzrun
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600

satellites = []
lines = []
next_satellite = 0

start_time = 0
total_time = 0

number_of_satellite = 8

def create_satellites():
    global start_time
    for count in range(0, number_of_satellite):
        satellite = Actor("satellite")
        satellite.pos = randint(40, WIDTH-40), randint(40, HEIGHT-40)
        satellites.append(satellite)
    start_time = time()

def draw():
    global total_time
    
    screen.blit("satellite", (0, 0))
    
    # 1. Draw white connecting lines
    for line in lines:
        screen.draw.line(line[0], line[1], (255, 255, 255))
        
    # 2. Draw satellite sprites and numbers
    number = 1
    for satellite in satellites:
        satellite.draw()
        screen.draw.text(str(number), (satellite.pos[0] - 5, satellite.pos[1] + 25), color="yellow", fontsize=24)
        number += 1

    # 3. Highlight current active satellite in green so you know click registered
    if 0 < next_satellite <= number_of_satellite:
        screen.draw.circle(satellites[next_satellite - 1].pos, 30, (0, 255, 0))
        
    # 4. Display timer and target prompt
    if next_satellite < number_of_satellite:
        total_time = time() - start_time
        screen.draw.text(f"Next Target: {next_satellite + 1}", (10, 45), color="cyan", fontsize=22)
    else:
        screen.draw.text("COMPLETE!", (10, 45), color="green", fontsize=22)

    screen.draw.text(str(round(total_time, 1)), (10, 10), fontsize=30)

def update():
    pass

def on_mouse_down(pos):
    global next_satellite, lines
    
    if next_satellite < number_of_satellite:
        if satellites[next_satellite].collidepoint(pos):
            if next_satellite:
                lines.append((satellites[next_satellite-1].pos, satellites[next_satellite].pos))
            next_satellite += 1
        else:
            # Wrong click resets progress
            lines = []
            next_satellite = 0

create_satellites()

pgzrun.go()