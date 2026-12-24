import os

ENTRY = "3:04 p.m. Brenda from Accounting watered her fern twice today. I'm down to a coffee ring and abandonment issues. Refill me before I join the plant union."

def validate(entry):
    # Gate: UTF-8 text of 1 to 159 characters, not only white space.
    if not 1 <= len(entry) <= 159:
        raise ValueError(f"entry length {len(entry)} outside gate 1-159")
    if not entry.strip():
        raise ValueError("entry is only white space")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    return entry

def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
