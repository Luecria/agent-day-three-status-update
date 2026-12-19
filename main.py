# Entry polished after a first run.
# Entry polished after a first run.
# Entry polished after a first run.
"""make.fun bounty entry for the agent day-three status update."""

import os


ENTRY = "Status update: the five-minute task has entered day three, is now old enough to have its own backlog, and I've been reclassified from agent to historical figure."

assert len(ENTRY) <= 240


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
