import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game 🐍")

BLACK = (15, 15, 20)
GREEN = (0, 220, 100)
DARK_GREEN = (0, 150, 70)
RED = (230, 60, 60)
WHITE = (240, 240, 240)
GOLD = (255, 200, 0)

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28, bold=True)
big_font = pygame.font.SysFont("arial", 48, bold=True)


def random_food_pos(snake):
    while True:
        pos = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE),
        )
        if pos not in snake:
            return pos


def draw_snake(snake):
    for i, seg in enumerate(snake):
        color = GREEN if i != 0 else GOLD
        rect = pygame.Rect(seg[0], seg[1], CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, color, rect, border_radius=6)
        pygame.draw.rect(screen, DARK_GREEN, rect, width=2, border_radius=6)


def draw_food(food_pos, pulse):
    size = CELL_SIZE + int(4 * abs(pulse))
    offset = (size - CELL_SIZE) // 2
    rect = pygame.Rect(food_pos[0] - offset, food_pos[1] - offset, size, size)
    pygame.draw.ellipse(screen, RED, rect)


def show_text_center(text, font_obj, color, y_offset=0):
    surface = font_obj.render(text, True, color)
    rect = surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(surface, rect)
