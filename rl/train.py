import torch


from env.flappy_env import FlappyBirdEnv
from rl.agent import DQNAgent

EPISODES = 500

env = FlappyBirdEnv()
agent = DQNAgent(state_size=4, action_size=2)

for episode in range(EPISODES):
    state = env.reset()
    total_reward = 0

    while True:
        action = agent.act(state)
        next_state, reward, done = env.step(action)

        agent.remember(state, action, reward, next_state, done)
        agent.replay()

        state = next_state
        total_reward += reward

        if done:
            break

    print(f"Episode {episode+1} | Total Reward: {total_reward:.2f}")

torch.save(agent.model.state_dict(), "models/dqn_flappy.pth")
print("Model saved to models/dqn_flappy.pth")
