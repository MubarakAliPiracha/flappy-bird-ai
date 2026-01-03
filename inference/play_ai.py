import pygame
import torch
import sys
from rl.model import DQN
from env.flappy_env import FlappyBirdEnv

# =========================
# LOAD TRAINED MODEL
# =========================
model = DQN(state_size=4, action_size=2)
model.load_state_dict(torch.load("models/dqn_flappy.pth"))
model.eval()

# =========================
# INIT GAME + ENV
# =========================
pygame.init()
WIDTH, HEIGHT = 400, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird AI")

CLOCK = pygame.time.Clock()
FPS = 60

# Colors
BLUE = (50, 150, 255)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)

env = FlappyBirdEnv()
state = env.reset()

BIRD_RADIUS = 15
PIPE_WIDTH = env.PIPE_WIDTH

# =========================
# MAIN LOOP
# =========================
run = True
while run:
    CLOCK.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            sys.exit()

    # AI ACTION
    with torch.no_grad():
        state_tensor = torch.FloatTensor(state)
        action = torch.argmax(model(state_tensor)).item()

    # ENV STEP
    state, reward, done = env.step(action)

    if done:
        state = env.reset()

    # =========================
    # DRAW GAME
    # =========================
    WIN.fill(BLUE)

    # Draw bird
    pygame.draw.circle(
        WIN,
        WHITE,
        (env.BIRD_X, int(env.bird_y)),
        BIRD_RADIUS
    )

    # Draw pipes
    for pipe in env.pipes:
        top = pygame.Rect(pipe["x"], 0, PIPE_WIDTH, pipe["gap_y"] - env.PIPE_GAP // 2)
        bottom = pygame.Rect(
            pipe["x"],
            pipe["gap_y"] + env.PIPE_GAP // 2,
            PIPE_WIDTH,
            HEIGHT
        )
        pygame.draw.rect(WIN, GREEN, top)
        pygame.draw.rect(WIN, GREEN, bottom)

    pygame.display.update()
