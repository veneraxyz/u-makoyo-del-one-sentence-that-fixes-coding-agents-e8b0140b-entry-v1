"""Write one system-prompt sentence for AI coding agents to /output/entry.txt.

The sentence targets the broken verification loop: agents declaring work done
without checking calls against the real library/docs or running the tests.
"""

import os

SENTENCE = (
    "Before declaring any task done, verify each API you introduced or "
    "changed against the installed version, confirm the observed tests "
    "support your claim, and disclose anything you could not verify."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
