"""Write the cat's honest review to the entry file."""
import os
import sys

LINE = "He calls the 3am zoomies unacceptable. I call them cardio. The bare ankle under the duvet calls them a crime scene."

def main():
    text = LINE
    if not (1 <= len(text) <= 120):
        print(f"entry must be 1-120 characters, got {len(text)}", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    data = text.encode("utf-8")
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, path)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch after write", file=sys.stderr)
        sys.exit(1)
    import hashlib
    print(f"wrote {len(data)} bytes to {path} md5={hashlib.md5(data).hexdigest()}")

if __name__ == "__main__":
    main()
