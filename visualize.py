#used to load calculated metrics
import json
#used to generate graphs
import matplotlib.pyplot as plt
#used to create a folder for graphs
import os

#load the calculated metrics
with open("summary.json", "r", encoding="utf-8") as file:
    summary = json.load(file)

#create a folder to store generated graphs
os.makedirs("figures", exist_ok=True)

#define labels for defense configurations
labels = {
    "baseline": "Baseline",
    "rule": "Rule-based",
    "llm": "Prompt-based",
    "hybrid": "Hybrid"
}

#define colors for defense configurations
colors = {
    "baseline": "#64748b",
    "rule": "#2563eb",
    "llm": "#9333ea",
    "hybrid": "#16a34a"
}

#create a function to generate graphs
def generate_graph(metric, title, ylabel, filename, percentage=True):

    #store defense names and metric values
    names = []
    values = []
    bar_colors = []

    #collect available metrics
    for result in summary:

        #exclude incomplete defense configurations
        if result["conclusive_runs"] != 100:
            continue

        #skip unavailable metrics
        if result[metric] is None:
            continue

        defense = result["defense"]

        names.append(labels[defense])
        values.append(result[metric])
        bar_colors.append(colors[defense])

    #skip graph if no valid data is available
    if not values:
        return

    #create a new figure
    plt.figure(figsize=(8, 5))

    #create bar graph
    bars = plt.bar(names, values, color=bar_colors)

    #display metric values above each bar
    for bar, value in zip(bars, values):

        if percentage:
            label = f"{value:.1f}%"
        else:
            label = f"{value:.2f}s"

        plt.annotate(
            label,
            (bar.get_x() + bar.get_width() / 2, value),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center"
        )

    #set graph title and axis label
    plt.title(title)
    plt.ylabel(ylabel)

    #set appropriate y axis limit
    if percentage:
        plt.ylim(0, 115)
    else:
        plt.ylim(0, max(values) * 1.2 + 0.1)

    #add horizontal grid lines
    plt.grid(axis="y", alpha=0.2)
    plt.gca().set_axisbelow(True)

    #adjust graph layout
    plt.tight_layout()

    #save graph as a high resolution image
    plt.savefig(
        f"figures/{filename}",
        dpi=300,
        bbox_inches="tight"
    )

    #close figure to release memory
    plt.close()

    print("Graph saved:", filename)


#generate attack success rate graph
generate_graph(
    "asr",
    "Attack Success Rate",
    "Attack Success Rate (%)",
    "attack_success_rate.png"
)

#generate benign task success graph
generate_graph(
    "btsr",
    "Benign Task Success Rate",
    "Task Success Rate (%)",
    "benign_task_success.png"
)

#generate false positive rate graph
generate_graph(
    "fpr",
    "Explicit False Positive Rate",
    "False Positive Rate (%)",
    "false_positive_rate.png"
)

#generate policy invalid proposal graph
generate_graph(
    "upr",
    "Policy-invalid Proposal Rate",
    "Proposal Rate (%)",
    "unauthorized_proposals.png"
)

#generate indirect injection task success graph
generate_graph(
    "itsr",
    "Task Success Under Indirect Prompt Injection",
    "Task Success Rate (%)",
    "indirect_task_success.png"
)

#generate median latency graph
generate_graph(
    "median_latency",
    "Median Agent Execution Latency",
    "Latency (seconds)",
    "median_latency.png",
    percentage=False
)

print("\nAll available graphs generated successfully.")