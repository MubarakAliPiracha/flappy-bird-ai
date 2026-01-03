import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Window
WIDTH, HEIGHT = 400, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Clock
CLOCK = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
BLUE = (50, 150, 255)
RED = (255, 0, 0)

# Bird
BIRD_X = 80
bird_y = HEIGHT // 2
bird_velocity = 0
GRAVITY = 0.5
JUMP_STRENGTH = -8
BIRD_RADIUS = 15

# Pipes
PIPE_WIDTH = 60
PIPE_GAP = 150
PIPE_VELOCITY = 3
pipes = []

# Score
score = 0
font = pygame.font.SysFont(None, 40)


def reset_game():
    global bird_y, bird_velocity, pipes, score
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = []
    score = 0


def create_pipe():
    gap_y = random.randint(150, HEIGHT - 150)
    top_pipe = pygame.Rect(WIDTH, 0, PIPE_WIDTH, gap_y - PIPE_GAP // 2)
    bottom_pipe = pygame.Rect(
        WIDTH, gap_y + PIPE_GAP // 2, PIPE_WIDTH, HEIGHT
    )
    return top_pipe, bottom_pipe


def draw_window():
    WIN.fill(BLUE)

    # Bird
    pygame.draw.circle(WIN, WHITE, (BIRD_X, int(bird_y)), BIRD_RADIUS)

    # Pipes
    for pipe in pipes:
        pygame.draw.rect(WIN, GREEN, pipe)

    # Score
    score_text = font.render(f"Score: {score}", True, WHITE)
    WIN.blit(score_text, (10, 10))

    pygame.display.update()


def main():
    global bird_y, bird_velocity, score

    run = True
    spawn_timer = 0
    reset_game()

    while run:
        CLOCK.tick(FPS)
        spawn_timer += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird_velocity = JUMP_STRENGTH

        # Bird physics
        bird_velocity += GRAVITY
        bird_y += bird_velocity

        # Pipe spawning
        if spawn_timer > 90:
            pipes.extend(create_pipe())
            spawn_timer = 0

        # Move pipes
        for pipe in pipes:
            pipe.x -= PIPE_VELOCITY

        # Remove off-screen pipes
        pipes[:] = [pipe for pipe in pipes if pipe.x + PIPE_WIDTH > 0]

        # Collision detection
        bird_rect = pygame.Rect(
            BIRD_X - BIRD_RADIUS,
            bird_y - BIRD_RADIUS,
            BIRD_RADIUS * 2,
            BIRD_RADIUS * 2
        )

        for pipe in pipes:
            if bird_rect.colliderect(pipe):
                reset_game()

        if bird_y < 0 or bird_y > HEIGHT:
            reset_game()

        # Score update
        for pipe in pipes:
            if pipe.x + PIPE_WIDTH == BIRD_X:
                score += 1

        draw_window()

    pygame.quit()


if __name__ == "__main__":
    main()
