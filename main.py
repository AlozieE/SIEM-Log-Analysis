import matplotlib.pyplot as plt
from collections import Counter

def show_chart(fail_counts):
    ips = [ip for ip, _ in fail_counts.most_common(5)]
    counts = [count for _, count in fail_counts.most_common(5)]
    plt.bar(ips, counts)
    plt.title("Top 5 IPs with Most Failed Login Attempts")
    plt.xlabel("IP Address")
    plt.ylabel("Failed Attempts")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    fail_counts = Counter({
        "192.168.1.1": 50,
        "192.168.1.2": 40,
        "192.168.1.3": 30,
        "192.168.1.4": 20,
        "192.168.1.5": 10,
    })
    show_chart(fail_counts)