import os

LINE = (
    "Uber for goldfish: subscription rides in tiny bowls, monetized by "
    "selling the water back to their owners monthly."
)


def main():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
