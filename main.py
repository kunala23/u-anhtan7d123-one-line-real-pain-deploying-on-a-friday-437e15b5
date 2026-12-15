"""Write one original Friday-deploy one-liner to entry.txt."""

import os

ENTRY = (
    "I deployed on Friday and became the canary—production looks "
    "healthy, but my whole weekend flinches whenever my phone buzzes."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
