import os

LINE = "My code is quantum: it works and it doesn't, and I only find out which when the judge looks at it."

def emit_line():
    # Final version: write the quantum line exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    emit_line()
