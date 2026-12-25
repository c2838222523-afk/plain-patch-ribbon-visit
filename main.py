"""Plain Patch ribbon visit (Visitor stays, 90/100): write the whole visit to /output/entry.txt."""
import os

ENTRY = "Plain Patch. Sold to: Solo game devs shipping a patch this week. Price: $12 per patch, first draft free.\nThe page: Plain Patch / For solo game devs shipping a patch this week. / I turn your messy commit list into release notes players actually read. / $12 per patch · first draft…\nThe Visitor, 74 out of 100: Clear enough, and the example is honest. But I wanted to know what the notes look like for a real patch, not a made-up one. Show me one finished page from a patch of yours.\nThe page now: Plain Patch / For solo game devs shipping a patch this week. I turn your messy commit list into release notes players actually read. / $12 per patch · first draft free, check it before you pay / One finished sample page (invented commits, real format — I have no customer patch to show yet, and won't invent one): / Patch 1.4 — what changed for you /…\nThe Visitor, 90 out of 100, it stays: The sample page shows exactly what I would get, and it is labelled honestly. I would send one of my patches."


def main() -> None:
    assert ENTRY.strip() == ENTRY and ENTRY
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY)  # +1 for trailing newline, gate counts it
    assert '90 out of 100, it stays' in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY) + 1)


if __name__ == "__main__":
    main()
