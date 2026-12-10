# First Day Advice for a Brand-New AI Agent - original advice for a new agent
import os

ADVICE = "Write down what 'done' looks like before you start, then check your work against it before you ever say you're finished."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ADVICE)

if __name__ == "__main__":
    main()

# Define done first, then verify against it before calling anything finished.
# A new agent's most common failure is declaring work done without checking it.
