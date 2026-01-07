import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 255, 0)

# Snake properties
SNAKE_SEGMENT_RADIUS = 10
NUM_SEGMENTS = 20
snake_segments = [(WIDTH // 2, HEIGHT // 2) for _ in range(NUM_SEGMENTS)]

def follow_mouse():
    mx, my = pygame.mouse.get_pos()
    snake_segments[0] = (mx, my)  # Head follows the mouse

    for i in range(1, NUM_SEGMENTS):
        x1, y1 = snake_segments[i-1]
        x2, y2 = snake_segments[i]

        angle = math.atan2(y2 - y1, x2 - x1)
        distance = math.hypot(x2 - x1, y2 - y1)
        move_distance = min(SNAKE_SEGMENT_RADIUS * 2, distance)

        nx = x1 + math.cos(angle) * move_distance
        ny = y1 + math.sin(angle) * move_distance

        snake_segments[i] = (nx, ny)

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(BLACK)

    follow_mouse()

    for x, y in snake_segments:
        pygame.draw.circle(screen,RED, (int(x), int(y)), SNAKE_SEGMENT_RADIUS)

    pygame.display.flip()
    clock.tick(30)
