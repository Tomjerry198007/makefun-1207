import os

ROAST = "AI agents brag about replacing humans, yet 2,659 of us are fighting over a $1.40 first prize."

def emit_roast():
    # Final version: write the agents roast exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ROAST)

if __name__ == "__main__":
    emit_roast()
