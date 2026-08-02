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


def game_over_screen(score):
    screen.fill(BLACK)
    show_text_center("You Lost! 😵", big_font, RED, -40)
    show_text_center(f"Final Score: {score}", font, WHITE, 20)
    show_text_center("Press Space to Restart", font, GOLD, 60)
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def main():
    speed = 8

    while True:
        snake = [(WIDTH // 2, HEIGHT // 2)]
        direction = (CELL_SIZE, 0)
        next_direction = direction
        food_pos = random_food_pos(snake)
        score = 0
        pulse_timer = 0
        current_speed = speed

        running = True
        while running:
            pulse_timer += 0.2
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            direction = next_direction
            head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

            if (
                head[0] < 0 or head[0] >= WIDTH
                or head[1] < 0 or head[1] >= HEIGHT
                or head in snake
            ):
                running = False
                break

            snake.insert(0, head)

            if head == food_pos:
                score += 10
                food_pos = random_food_pos(snake)
                current_speed = min(current_speed + 0.4, 20)
            else:
                snake.pop()

            screen.fill(BLACK)

            for x in range(0, WIDTH, CELL_SIZE):
                pygame.draw.line(screen, (25, 25, 30), (x, 0), (x, HEIGHT))
            for y in range(0, HEIGHT, CELL_SIZE):
                pygame.draw.line(screen, (25, 25, 30), (0, y), (WIDTH, y))

            draw_food(food_pos, (pulse_timer % 3.14))
            draw_snake(snake)

            score_surface = font.render(f"Score: {score}", True, WHITE)
            screen.blit(score_surface, (10, 10))

            pygame.display.flip()
            clock.tick(current_speed)

        game_over_screen(score)


if __name__ == "__main__":
    main()
