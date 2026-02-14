import win32gui
import time
import math
import random
from win32api import GetSystemMetrics

#solve the equation x^2 + y^2 = 1 given x
#also it remembers if y is positive or negative
def circle_thing(x, y):
    if y >= 0:
        is_positive = True
    else:
        is_positive = False

    y = math.sqrt(1 - (x * x))

    if is_positive:
        pass
    else:
        y = -y

    return y

presets = ['add presets here!']

for i, preset in enumerate(presets):
    print(f'{i}: {preset}')

window_name = input('enter name of window or use a preset:\n')

if window_name.isdigit():
    window_name = presets[int(window_name)]

window = win32gui.FindWindow(None, window_name)
window_position = win32gui.GetWindowRect(window)

window_width = window_position[2] - window_position[0]
window_height = window_position[3] - window_position[1]

win32gui.MoveWindow(window, window_position[0], window_position[1], window_width, window_height, True)

screen_size = [GetSystemMetrics(0), GetSystemMetrics(1)]


print('starting in 3')
time.sleep(1)
print('starting in 2')
time.sleep(1)
print('starting in 1')
time.sleep(1)
print('starting!')


v1 = random.random()
v2 = circle_thing(v1,69)

if random.randint(0,1) == 1:
    v1 = -v1
if random.randint(0,1) == 1:
    v2 = -v2

move_speed = 7
change = 0.05

print(v1,v2)

hit_side = False
hit_top = False

stuck = 0

while True:
    frame_time = time.time()

    if stuck >= 20:
        win32gui.MoveWindow(window, 50, 50, window_width, window_height, True)
        window_position = win32gui.GetWindowRect(window)

    # if hit_side or hit_top:
    #     move_speed += 3

    window_position = win32gui.GetWindowRect(window)

    win32gui.MoveWindow(window, round((window_position[0] + (move_speed * v1))), round((window_position[1] + (move_speed * v2))), window_width, window_height, False) #least readable line of code ever?

    # if hit_side or hit_top:
    #     move_speed -= 3

    hit_side = False
    hit_top = False

    window_position = win32gui.GetWindowRect(window)

    if window_position[0] >= screen_size[0] - window_width or window_position[0] <= 0:
        random_change = (random.random() * change) - (change/2)

        if -v1 + random_change > 1 or -v1 + random_change < -1:
            random_change = 0

        v1 = - v1 + random_change
        v2 = circle_thing(v1,v2)

        hit_side = True
        stuck += 2

    elif stuck > 0:
        stuck -= 1

    if window_position[1] >= screen_size[1] - window_height or window_position[1] <= 0:
        random_change = (random.random() * change) - (change/2)

        if -v2 + random_change > 1 or -v2 + random_change < -1:
            random_change = 0

        v2 = - v2 + random_change
        v1 = circle_thing(v2,v1)

        hit_top = True
        stuck += 2

    elif stuck > 0:
        stuck -= 1

    if hit_side and hit_top:
        print("omg it just hit a corner thats wild")

    time_elapsed = time.time() - frame_time
    if time_elapsed < 1/60:
        time.sleep(1/60 - time_elapsed)