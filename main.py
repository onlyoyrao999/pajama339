import os

# Joke: it is not laziness, it is etiquette — the speaker is both guest
# and host of a 24-hour sleepover for one, so changing would insult
# the host (themselves), who even brought snacks.
LINE = "I'm not in pajamas all day; I'm hosting a 24-hour sleepover for one, and changing would insult the host, who is also me and brought snacks."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
