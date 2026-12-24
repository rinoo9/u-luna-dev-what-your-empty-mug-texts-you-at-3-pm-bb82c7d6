# Still Empty, Rafi -- a 3 PM text from the mug itself.
import os

MESSAGE_PARTS = [
    "3:04 PM. You've checked me six times since lunch, Rafi.",
    "I'm still empty.",
    "The kettle is two steps away and frankly embarrassed for both of us.",
]


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    note = " ".join(MESSAGE_PARTS)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(note + "\n")
    os.chmod(path, 0o644)
    print(note)  # same text the judge reads from entry.txt


main()
