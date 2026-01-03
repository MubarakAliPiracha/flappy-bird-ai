Flappy Bird Reinforcement Learning Agent (DQN)

This project implements a reinforcement learning system that trains an autonomous agent to play the Flappy Bird game using a Deep Q-Network (DQN). The purpose of this project is to demonstrate reinforcement learning system design and machine learning engineering workflows rather than to enhance gameplay.

The classic Flappy Bird game is used as a controlled environment in which an AI agent replaces human input. Instead of keyboard actions, the agent learns a policy that decides whether to jump or do nothing based on the current game state. The project is structured to mirror real-world ML systems by separating game logic, environment modeling, model training, and inference.

Reinforcement Learning Formulation

State Space:
At each timestep, the agent observes a numerical state vector consisting of:

Bird vertical position

Bird vertical velocity

Distance to the next pipe

Vertical position of the pipe gap center

Action Space:

0: Do nothing

1: Jump

Reward Function:

+0.1 for each timestep survived

+1.0 for successfully passing a pipe

-1.0 for collision or leaving the game bounds

Model Architecture

The agent is implemented using a Deep Q-Network (DQN) in PyTorch. The network is a fully connected neural network with ReLU activations. Training uses experience replay, epsilon-greedy exploration, Mean Squared Error loss, and the Adam optimizer.

Project Structure

flappy-bird-ai/
game/ Human-playable Flappy Bird game built with Pygame
env/ Custom reinforcement learning environment
rl/ DQN model, agent logic, and training loop
inference/ Visual AI gameplay using the trained model
models/ Saved trained model files
requirements.txt
README.txt

How to Run

To play the game manually (human control):
Run: python game/flappy.py
Controls: Press SPACE to jump

To train the AI agent:
Run: python -m rl.train
Training runs for a fixed number of episodes and prints the total reward per episode. The trained model is saved to models/dqn_flappy.pth.

To watch the trained AI play the game:
Run: python -m inference.play_ai
The game window opens and the AI controls the bird autonomously.

Key Takeaways

This project demonstrates end-to-end reinforcement learning system design, including environment modeling, reward shaping, training, model persistence, and real-time inference. It also highlights practical limitations of reinforcement learning in small, stochastic environments and emphasizes ML engineering principles over game optimization.

Technologies Used

Python
PyTorch
Pygame
NumPy