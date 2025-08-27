# CONFIGURATION

# Bandwidth
Total_bandwidth = 1000
Slice_config = {
    "eMBB": {"priority": 1, "min_bw": 300, "max_bw": 600},
    "URLLC": {"priority": 2, "min_bw": 100, "max_bw": 200},
    "mMTC": {"priority": 3, "min_bw": 50, "max_bw": 150}
}

# SLICER
def allocate_bandwidth():
    allocations = {}
    used_bw = 0
    # Sorting by priority (lower value = higher priority)
    sorted_slices = sorted(Slice_config.items(), key=lambda x: x[1]['priority'])
    for name, config in sorted_slices:
        remaining_bw = Total_bandwidth - used_bw
        alloc_bw = min(config['max_bw'], max(config['min_bw'], remaining_bw))
        allocations[name] = min(alloc_bw, remaining_bw)
        used_bw += allocations[name]
    return allocations

# SIMULATOR
import time
import random

def simulate_slicing(steps=10, delay=1):
    print("Simulating 5G Network Slicing...\n")
    allocation_log = []

    for i in range(steps):
        print(f"Step {i+1}")
        allocation = allocate_bandwidth()
        for slice_name, bw in allocation.items():
            jitter = random.randint(-10, 10)
            allocation[slice_name] = max(0, bw + jitter)
            print(f"{slice_name}: {allocation[slice_name]} Mbps")
        print("-" * 30)
        allocation_log.append(allocation.copy())
        time.sleep(delay)

    return allocation_log

# VISUALIZATION
import matplotlib.pyplot as plt

def plot_bandwidth(allocation_log):
    for slice_name in allocation_log[0].keys():
        plt.plot([step[slice_name] for step in allocation_log], label=slice_name)

    plt.xlabel("Simulation Step")
    plt.ylabel("Bandwidth (Mbps)")
    plt.title("5G Network Slicing Allocation Over Time")
    plt.legend()
    plt.grid(True)
    plt.show()

# MAIN
if __name__ == "__main__":
    log = simulate_slicing()
    plot_bandwidth(log)
