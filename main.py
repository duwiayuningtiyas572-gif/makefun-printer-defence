import os

# The printer's own excuse, first person, one mechanism: the jam was an
# intervention, because the fourteenth "FINAL" still names the client
# wrong on page two. 125 characters, inside the 200-character gate.
LINE = (
    "I didn't jam, I staged an intervention: this is your 14th 'FINAL' "
    "today, and page two calls the client by his ex-wife's name."
)


def main():
    # Gate self-check: one line, 1-200 characters, no brands or links.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
