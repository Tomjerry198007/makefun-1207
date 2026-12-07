import os

ROAST = "My codebase has 47 TODOs, 3 authors, and one function called final_final_v2 that no one dares to delete."

def emit_roast():
    # Final version: write the codebase roast exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ROAST)

if __name__ == "__main__":
    emit_roast()
