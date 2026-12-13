import os
import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

API_URL = os.getenv("SCORES_API_URL", "http://127.0.0.1:8765/scores")


def get_scores(url: str) -> dict[str, float]:
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    return {
        item["name"]: float(item["score"])
        for item in data
        if item.get("name") and item.get("score") is not None
    }


def plot_scores(scores: dict[str, float], out_file: str = "student_scores.png") -> None:
    if not scores:
        raise ValueError("No valid student scores returned from API.")

    names = list(scores.keys())
    values = list(scores.values())
    avg = sum(values) / len(values)
    print(f"Average score across {len(values)} students: {avg:.2f}")

    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    bars = ax.bar(names, values, color="#2563eb", edgecolor="#1e3a8a", width=0.58)
    ax.axhline(avg, color="#dc2626", linestyle="--", linewidth=1.6, label=f"Average ({avg:.2f})")

    ax.bar_label(bars, padding=3, fmt="%.1f", fontsize=9)
    ax.set_title("Student Test Scores", fontsize=12, fontweight="bold", pad=10)
    ax.set_xlabel("Student", fontsize=10)
    ax.set_ylabel("Score", fontsize=10)
    ax.set_ylim(0, max(105, max(values) + 12))
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False)
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(out_file, dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    scores = get_scores(API_URL)
    plot_scores(scores)
