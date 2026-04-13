import matplotlib.pyplot as plt


def plot_metric_bar(df, metric_name):
    plt.figure(figsize=(8, 5))
    plt.bar(df["policy"], df[metric_name])
    plt.title(metric_name)
    plt.ylabel(metric_name)
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()