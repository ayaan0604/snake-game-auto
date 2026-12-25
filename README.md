# Snake Game AI

An AI-powered Snake game built with **Python, Pygame, NumPy, and Scikit-learn**. Instead of relying on predefined rules, the agent learns to play Snake through reinforcement learning, gradually improving its decisions based on rewards and penalties.

The project implements a Deep Q-Learning-inspired approach using a neural network to estimate action values, an experience replay buffer, and an epsilon-greedy exploration strategy.

![](training.gif)

## Features

- **AI-controlled gameplay:** The agent independently navigates the game, searches for food, and avoids collisions.
- **Reinforcement learning:** Learns through positive rewards for collecting food and negative rewards for dying.
- **Neural network:** Uses Scikit-learn's `MLPRegressor` with two hidden layers of 256 and 128 neurons.
- **Experience replay:** Stores previous game transitions and uses batches of experiences for training.
- **Exploration vs. exploitation:** Uses an epsilon-greedy strategy to balance random actions with learned decisions.
- **Model persistence:** Saves trained model weights using Joblib and supports loading them in subsequent sessions.
- **Training visualization:** Plots individual game scores and average scores to track learning progress.
- **Manual gameplay:** Includes a keyboard-controlled version of Snake.

## How It Works

The agent follows a reinforcement learning loop in which it observes the game, chooses an action, receives feedback, and updates its model.

### 1. State Representation

The agent observes the game through an 11-feature state vector:

| Feature group | Information |
|---|---|
| Danger detection | Whether moving forward, right, or left leads to a collision |
| Current direction | Whether the snake is moving up, down, left, or right |
| Food location | Whether the apple is to the left, right, above, or below the snake |

This compact representation gives the model information about its immediate surroundings and the relative position of the food.

### 2. Action Space

The agent chooses between three possible actions relative to its current direction:

- **Straight:** Continue moving in the current direction.
- **Right:** Turn 90 degrees to the right.
- **Left:** Turn 90 degrees to the left.

### 3. Reward System

The agent receives feedback based on its actions:

| Event | Reward |
|---|---:|
| Collecting an apple | +10 |
| Collision or game over | -10 |
| Normal movement | 0 |

The model uses these rewards to estimate the long-term value of its actions.

### 4. Learning and Training

The learning pipeline uses:

- **MLPRegressor:** Estimates Q-values for the three available actions.
- **Bellman equation:** Updates action-value targets using immediate rewards and estimated future rewards.
- **Experience replay:** Stores past transitions and samples them for additional training.
- **Epsilon-greedy policy:** Introduces randomness during training so the agent can explore different actions.

The model is trained through both short-term updates after individual moves and long-term updates using batches of stored experiences.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pygame | Game logic, rendering, and keyboard input |
| NumPy | State representation and numerical operations |
| Scikit-learn | Neural network implementation using MLPRegressor |
| Joblib | Model serialization and persistence |
| Matplotlib | Training score visualization |
| IPython | Interactive plot display |

## Project Structure

```text
snake-game-auto/
│
├── agent.py          # RL agent and training loop
├── autoplay.py       # Runs the game using a saved model
├── game.py           # Game mechanics and collision detection
├── snake.py          # Snake movement and direction handling
├── apple.py          # Apple placement and positioning
├── blocks.py         # Base block representation
├── model.py          # Neural network and Q-learning trainer
├── config.py         # Game dimensions and color configuration
├── ui.py             # Pygame rendering
├── helper.py         # Training score visualization
│
├── saved_model.pkl   # Saved trained model (if included)
├── requirements.txt  # Project dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9 or later
- pip
- A desktop environment capable of running Pygame

### 1. Clone the Repository

```bash
git clone https://github.com/ayaan0604/snake-game-auto.git
cd snake-game-auto
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

Create a `requirements.txt` file containing:

```text
pygame
numpy
scikit-learn
joblib
matplotlib
ipython
```

Then install the dependencies:

```bash
pip install -r requirements.txt
```

### 4. Train the Agent

Run:

```bash
python agent.py
```

The game window will open and the agent will begin playing and learning.

Training progress is displayed through the game score and a plot showing individual scores alongside the average score.

The trained model is saved as `saved_model.pkl` when a new high score is achieved.

### 5. Run the Saved Model

To launch the AI playback script:

```bash
python autoplay.py
```

This script loads the saved model and runs the game without manual keyboard control.

**Note:** A trained `saved_model.pkl` file is required for playback. If you are starting from scratch, train the agent first.

## Model Configuration

Some of the key training parameters are defined in `agent.py`:

| Parameter | Value | Description |
|---|---:|---|
| Learning rate | 0.001 | Controls the size of model updates |
| Discount factor (Gamma) | 0.9 | Determines the importance of future rewards |
| Batch size | 1000 | Number of experiences sampled for long-term training |
| Memory capacity | 100,000 | Maximum number of stored transitions |
| Hidden layers | 256, 128 | Neural network architecture |
| Maximum epsilon | 200 | Initial exploration threshold |

These parameters can be adjusted to experiment with different learning behaviours and training outcomes.

## Future Improvements

Some possible directions for extending the project:

- Expand the state representation with additional spatial information.
- Experiment with different neural network architectures.
- Introduce a target network for more stable Q-value updates.
- Improve reward shaping to encourage safer and more efficient navigation.
- Track training checkpoints and performance metrics across sessions.
- Experiment with different exploration schedules and replay strategies.

## Author

**Ayaan Ansari**

- GitHub: [@ayaan0604](https://github.com/ayaan0604)

---

This project was built as a practical exploration of reinforcement learning, neural networks, and game AI using Python.