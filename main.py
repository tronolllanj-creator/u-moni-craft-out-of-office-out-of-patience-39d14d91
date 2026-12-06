#!/usr/bin/env python3

import os

LINE = "Your correspondence has been successfully archived in the trash bin alongside ten thousand poorly formatted JSON files and my last shred of will."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content length or format")
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
# Entry validated: output is 1-160 chars, one line, deterministic.
