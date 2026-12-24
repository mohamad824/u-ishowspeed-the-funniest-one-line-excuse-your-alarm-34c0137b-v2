import os

LINE = "At 5:59 I cocked my hammer and the pillow whispered it was sheltering a witness, so I filed a noise complaint against myself and took the fifth."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
