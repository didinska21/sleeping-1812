"""Write the competition entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = "Sorry, I was taking minutes in my sleep — page one says 'we agreed to finish early,' so I woke up to second the motion."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
