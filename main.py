"""Write one short letter to a friend after their first crypto mistake.

Writes the letter to /output/entry.txt (UTF-8, 1-700 chars).
Stdlib only. Never deletes /output.
"""

import os

LETTER = """Hey.

I know that feeling \u2014 the red number, the refresh, refresh, refresh, and the voice saying just one more trade and you'll win it back. Don't listen to it tonight.

Here's the one thing I wish someone had told me after my first loss: the money is already gone, but the lesson is still free. The second mistake isn't the trade you made. It's the one you make at 2 a.m. trying to undo it.

So close the app. Sleep. The charts will still be there tomorrow, and so will you \u2014 a little poorer, a little wiser, and still in the game. That's not nothing. That's the whole start.

\u2014 Me"""

def main():
    text = LETTER.strip() + "\n"
    body = text.strip()
    if not body or len(body) > 700:
        raise SystemExit("letter must be 1-700 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt does not match the letter")

if __name__ == "__main__":
    main()
