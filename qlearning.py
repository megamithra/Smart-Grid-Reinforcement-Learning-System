import numpy as np
import random
import os

from environment import (
    GRID_SIZE,
    START,
    GOAL,
    OBSTACLES,
    GOAL_REWARD,
    OBSTACLE_REWARD,
    STEP_REWARD
)

from agent import ACTIONS, get_next_state
from training_monitor import store_reward, plot_rewards

# Hyperparameters
LEARNING_RATE = 0.1
DISCOUNT_FACTOR = 0.9
EPSILON = 0.1
EPISODES = 1000

# Q-table
q_table = np.zeros((GRID_SIZE, GRID_SIZE, len(ACTIONS)))


def get_reward(next_state):
    if next_state == GOAL:
        return GOAL_REWARD
    elif next_state in OBSTACLES:
        return OBSTACLE_REWARD
    else:
        return STEP_REWARD


def train():

    global q_table

    for episode in range(EPISODES):

        state = START
        total_reward = 0

        for _ in range(100):  # safety limit
            if state == GOAL:
                break

            # epsilon-greedy
            if random.uniform(0, 1) < EPSILON:
                action_index = random.randint(0, len(ACTIONS) - 1)
            else:
                action_index = np.argmax(q_table[state[0], state[1]])

            action = ACTIONS[action_index]
            next_state = get_next_state(state, action)

            reward = get_reward(next_state)
            total_reward += reward

            current_q = q_table[state[0], state[1], action_index]
            max_future_q = np.max(q_table[next_state[0], next_state[1]])

            q_table[state[0], state[1], action_index] = current_q + LEARNING_RATE * (
                reward + DISCOUNT_FACTOR * max_future_q - current_q
            )

            state = next_state

        store_reward(total_reward)

        if episode % 100 == 0:
            print(f"Episode {episode} completed")

    print("Training Completed!")

    # save Q-table safely
    os.makedirs("models", exist_ok=True)
    np.save("models/qtable.npy", q_table)

    print("Q-table saved!")

    # save plot
    plot_rewards()

    print("Reward plot saved!")


if __name__ == "__main__":
    train()