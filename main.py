import os

ENTRY = "Crumble feta into a sizzling dry pan, crack one egg over it and cover for 60 seconds: a salty, lacy cheese crust under a jammy yolk \u2014 scoop onto toast, eat immediately."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
