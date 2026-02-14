from pygame._sdl2 import Window
import pygame
import time
import random
import math
from pathlib import Path
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    KEYDOWN,
    QUIT,
    K_SPACE
)
pygame.init()

vine_boom = pygame.mixer.Sound(Path(__file__).parent.__str__() + r"\Vine Boom Sound Effect (Longer Verison For Real).mp3")

#x^2 + y^2 = 1
#y^2 = 1 - x^2
#y = sqrt(1 - x^2)

#solve the equation x^2 + y^2 = 1 given x
#also it remembers if y is positive or negative
def circle_thing(x, y):
    if y >= 0:
        is_positive = True
    else:
        is_positive = False
    
    #print(x)

    y = math.sqrt(1 - (x * x))

    if is_positive:
        pass
    else:
        y = -y

    return y


clock = pygame.time.Clock()

display_info = pygame.display.Info()
window_size = (display_info.current_w, display_info.current_h)

screen_width = 400
screen_height = 400
screen = pygame.display.set_mode([screen_width, screen_height]) #make window
title = "bouncing"
pygame.display.set_caption(title)

window = Window.from_display_module()
window.position = (screen_width/2, screen_height/2) # Will place the window around the screen


v1 = random.random()
v2 = circle_thing(v1,69)

if random.randint(0,1) == 1:
    v1 = -v1
if random.randint(0,1) == 1:
    v2 = -v2

move_speed = 10
change = 0.25

print(v1,v2)

hit_side = False
hit_top = False


time_since_last_second = time.time()
frames = 0
running = True
while running: #this is the game loop
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False
            
            elif event.key == pygame.K_SPACE:
                pass
                
    
    pressed_keys = pygame.key.get_pressed()

    window.position = (window.position[0] + (move_speed * v1)), (window.position[1] + (move_speed * v2))

    if window.position[0] >= window_size[0] - screen_width or window.position[0] <= 0:
        random_change = (random.random() * change) - (change/2)

        if -v1 + random_change > 1 or -v1 + random_change < -1:
            random_change = 0

        v1 = - v1 + random_change
        v2 = circle_thing(v1,v2)

        hit_side = True

    if window.position[1] >= window_size[1] - screen_height or window.position[1] <= 0:
        random_change = (random.random() * change) - (change/2)

        if -v2 + random_change > 1 or -v2 + random_change < -1:
            random_change = 0

        v2 = - v2 + random_change
        v1 = circle_thing(v2,v1)

        hit_top = True

    if hit_side and hit_top:
        print("omg it just hit a corner thats wild")
        vine_boom.play()
    hit_side = False
    hit_top = False
        

    pygame.display.flip() #update


    clock.tick(60)

    frames = frames + 1
    if (time.time() - time_since_last_second) >= 1:
        #print(frames)
        frames = 0
        time_since_last_second = time.time()
        
        #print(v1, v2, abs(v1)+abs(v2))


