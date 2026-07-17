from pygame import *
from settings import *
from keys import draw_keys, create_key_rects

init()
screen = display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
display.set_caption('Piano Game')

key_rects = create_key_rects(len(KEYS))
keys_list = list(KEYS.keys())
my_font = font.SysFont('Arial', 24)
pressed_keys = set()

def start_game(): pass
def open_settings(): pass
def exit_game(): quit()

running = True
while running:
    screen.fill(WHITE)


    for e in event.get():
        if e.type == QUIT:
            running = False