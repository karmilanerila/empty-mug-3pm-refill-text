import os

ENTRY = "3:04 p.m. Brenda from Accounting watered her fern twice today. I'm down to a coffee ring and abandonment issues. Refill me before I join the plant union."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
