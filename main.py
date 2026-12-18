"""Save the Burnt Rice: a three-step kitchen rescue (280-char gate)."""
import os

ENTRY = (
    "1. Off heat, lid on, never stir. Rest 5 min; steam loosens the top "
    "without lifting char.\n"
    "2. Spoon pale rice into a bowl in thin scoops, stopping above the "
    "brown layer; leave dark grains.\n"
    "3. Damp towel on top 2 min to drink the smoke, then fork-fluff; "
    "grains stay separate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
