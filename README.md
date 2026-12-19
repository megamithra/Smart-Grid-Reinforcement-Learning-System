# Smart Grid Reinforcement Learning System

An interactive Reinforcement Learning application that uses **Q-Learning** to train an intelligent agent to navigate a grid environment, avoid obstacles, and discover an optimal path to the destination.

The project demonstrates how reinforcement learning enables an agent to learn through repeated interactions with an environment and improve its decision-making using rewards and penalties.

## Project Overview

This project implements a Q-Learning algorithm to solve a grid-world navigation problem.

The agent explores the environment, learns from its actions, and updates its Q-Table based on the rewards received. Through training, it learns to identify an efficient path from the starting position to the goal while avoiding obstacles.

An interactive dashboard built with Streamlit provides visualizations and analytical insights into the agent's learning process.

## Technologies Used

- Python
- Reinforcement Learning
- Q-Learning
- Streamlit
- NumPy
- Pandas
- Matplotlib

## Key Features

- **Intelligent Pathfinding:** Uses Q-Learning to identify an optimal path.
- **Obstacle Avoidance:** Learns to navigate around obstacles.
- **Interactive Dashboard:** Displays the agent's learning and navigation results.
- **Q-Table Analysis:** Visualizes the learned Q-Values.
- **Q-Value Heatmap:** Provides a visual representation of the agent's learned values.
- **Path Analysis:** Displays and analyzes the selected navigation path.
- **Training Monitoring:** Tracks the agent's learning progress.
- **Advanced Insights:** Presents additional analytical visualizations.

## How Q-Learning Works

The agent learns through repeated interactions with the grid environment.

1. The agent observes its current state.
2. It selects an action based on its Q-Table and exploration strategy.
3. The environment returns a reward and the next state.
4. The agent updates its Q-Value using the Q-Learning update rule.
5. The process repeats until the agent learns an effective path.

### Q-Learning Update Formula

Q(s, a) = Q(s, a) + α [r + γ max Q(s', a') - Q(s, a)]

Where:

- **Q(s, a):** Current Q-Value.
- **α (Alpha):** Learning rate.
- **r:** Reward received.
- **γ (Gamma):** Discount factor.
- **s':** Next state.
- **a':** Next action.

## Project Structure

```text
Smart-Grid-Reinforcement-Learning-System/
│
├── models/
│   ├── qtable.npy
│   └── rewards_plot.png
│
├── agent.py
├── app.py
├── environment.py
├── qlearning.py
├── run_test.py
├── test.py
├── test_agent.py
├── training_monitor.py
├── visualization.py
│
├── advanced-insights.png
├── optimal-path-visualization.png
├── path-analysis.png
├── q-table-analysis.png
├── q-value-heatmap.png
│
├── requirements.txt
└── README.md
```

## Project Screenshots

### 1. Q-Table Analysis

Visual representation of the Q-Table learned by the reinforcement learning agent.

![Q-Table Analysis](q-table-analysis.png)

### 2. Path Analysis

Analysis of the navigation path selected by the trained agent.

![Path Analysis](path-analysis.png)

### 3. Q-Value Heatmap

Heatmap showing the learned Q-Values across the grid environment.

![Q-Value Heatmap](q-value-heatmap.png)

### 4. Optimal Path Visualization

Visualization of the optimal path discovered by the agent while avoiding obstacles.

![Optimal Path Visualization](optimal-path-visualization.png)

### 5. Advanced Insights

Additional analytical insights into the reinforcement learning process.

![Advanced Insights](advanced-insights.png)

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/megamithra/Smart-Grid-Reinforcement-Learning-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Smart-Grid-Reinforcement-Learning-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application will open in your default browser.

## Applications

- Reinforcement Learning education and experimentation.
- Grid-world navigation problems.
- Intelligent pathfinding simulations.
- Understanding agent-based decision-making.
- Q-Learning algorithm demonstrations.

## Future Enhancements

- Experiment with different exploration strategies.
- Compare Q-Learning with other reinforcement learning algorithms.
- Introduce larger and more complex grid environments.
- Improve training performance and visualization.
- Add customizable obstacles and starting/goal positions.

## Author

**Megamithra**

GitHub: https://github.com/megamithra

---

If you find this project interesting, consider giving the repository a ⭐ on GitHub!
