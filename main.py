LINE = (
    "I wrote the perfect reply in the shower, toweled off, and my brain "
    "filed it under 'sent' — I've been waiting ever since for your answer "
    "to a message that exists only in steam."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
