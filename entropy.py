import math
import argparse
from collections import Counter

def shannon_entropy(data):

    if not data:
        return 0

    counts = Counter(data)

    entropy = 0

    for count in counts.values():

        p = count / len(data)

        entropy -= p * math.log2(p)

    return entropy

parser = argparse.ArgumentParser(
    description="DNS Tunnel Entropy Detector"
)

parser.add_argument(
    "--data",
    required=True,
    help="String to analyze"
)

args = parser.parse_args()

value = shannon_entropy(args.data)

print("\n[String]")
print(args.data)

print("\n[Entropy]")
print(round(value, 4))

if value > 3.8:
    print("\n[ALERT] Possible DNS Tunnel Detected")
else:
    print("\n[NORMAL] Entropy within normal range")
