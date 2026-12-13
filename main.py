"""Write the one-line entry to /output/entry.txt.

Gate: UTF-8 text of 1 to 199 characters, not only white space.
"""

import os

LINE = "★★☆☆☆ Service: emptied me at 2:07 a.m. for a 'limited' jacket, then blamed me for rent. Ambience: lint, an expired coupon, and a gym card carried like a hostage note."


def check(line):
    """Mirror the gate so a bad edit fails here, not on the server."""
    assert "\n" not in line, "the entry must stay on one line"
    assert 1 <= len(line) <= 199, f"{len(line)} characters, gate is 199"
    assert line.strip(), "the entry must not be blank"
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
