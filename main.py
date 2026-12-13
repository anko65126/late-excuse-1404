"""Write the one-line excuse to /output/entry.txt."""
import os

LINE = (
    "Sorry I'm late — I was already outside when I realized I'd locked my "
    "keys, my phone, and my dignity inside, and after 40 minutes only two "
    "of those fit under the door."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
