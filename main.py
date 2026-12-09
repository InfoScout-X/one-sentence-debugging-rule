# Debugging rule entry: change one thing at a time. Revised in two passes.
TEXT = "When a bug won't reproduce, stop guessing and change one thing at a time: freeze the input, seed the random, and rerun until it fails the same way twice."


def main():
    print(TEXT)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
