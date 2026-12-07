from enum import Enum
from dataclasses import dataclass

class Colour(Enum):
    Yellow = "\x1b[43m \x1b[0m"
    Blue = "\x1b[44m \x1b[0m"
    Black = "\x1b[40m \x1b[0m"

@dataclass
class Pixel:
    row: int
    col: int
    colour: Colour

SCREEN_WIDTH = 72
SCREEN_HEIGHT = 32

# Using list comprehension instead of * to keep pixels independent
screen = [[Colour.Black for _ in range(SCREEN_WIDTH)] for _ in range(SCREEN_HEIGHT)]

def render(screen):
    for row in screen:
        for pixel in row:
            print(pixel.value, end="")
        print()

def draw_pixels(screen, pixels):
    for pixel in pixels:
        row, col = pixel.row, pixel.col
        if (row >= 0 and row < SCREEN_HEIGHT) and (col >= 0 and col < SCREEN_WIDTH):
            screen[row][col] = pixel.colour

render(screen)
print("---------------------------")

# Change one pixel (checks independence of pixels)
screen[30][70] = Colour.Blue

# Use draw_pixels method to change a few pixels
draw_pixels(screen, [
    Pixel(0, 0, Colour.Yellow),
    Pixel(31, 71, Colour.Blue),
    Pixel(5, 10, Colour.Yellow),
    Pixel(32, 0, Colour.Blue),
    Pixel(-1, 5, Colour.Yellow),
])

render(screen)
