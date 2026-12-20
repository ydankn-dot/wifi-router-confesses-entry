import os

# Revised: traded the generic "tired/unappreciated" complaint for a specific
# movie-night grudge with a deadpan punchline, kept to one short sentence.
LINE = (
    "I only die at the finale because that's when you hold me gently, "
    "whisper 'please,' and notice me \u2014 your smart fridge has been "
    "torrenting soup documentaries through me all night."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
