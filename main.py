import os

# One line, no trailing newline: the router enforces the owner's own promise.
ENTRY = "I cut out at the finale again because you've said 'just one episode' 312 nights in a row, liar."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
