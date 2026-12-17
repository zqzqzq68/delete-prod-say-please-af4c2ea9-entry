"""Leave one very polite note after a very impolite accident."""

import os

NOTE = (
    "Please forgive me: I deleted the production database; "
    "restore is underway, the kettle is on, and my DELETE key "
    "is ceremonially retired, with thanks."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
