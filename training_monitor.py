import matplotlib.pyplot as plt

rewards = []

def store_reward(r):
    rewards.append(r)


def plot_rewards(save_path="models/rewards_plot.png"):
    plt.figure()
    plt.plot(rewards)
    plt.title("Training Rewards")
    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.grid(True)

    plt.savefig(save_path)
    plt.close()