import os

ENTRY = "$49,180 next Friday: BTC is holding the $46,492 line that ends a nine-week losing streak, and short covering into thin year-end books lifts it toward the $50,000 ceiling without clearing it."


def main():
    assert 1 <= len(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
