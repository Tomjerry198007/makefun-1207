import os

SENTENCE = "LGTM — I reviewed the file names, skimmed the middle, and trusted the green checkmark with my whole career."

def emit_sentence():
    # Final version: write the review sentence exactly as entered.
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)

if __name__ == "__main__":
    emit_sentence()
