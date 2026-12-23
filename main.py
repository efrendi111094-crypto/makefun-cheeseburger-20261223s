"""One-line McDonald's-style cheeseburger recipe (<=160 characters).

Writes the line to /output/entry.txt; prints it when /output is absent.
"""
import os

TEXT = ("Toast 55g bun; smash 45g beef thin, salt, sear 2 min/side; "
        "melt 15g American cheese; top 5g pickles, 3g onion, "
        "8g ketchup, 3g mustard; wrap 1 min, eat hot.")


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
