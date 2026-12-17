#!/usr/bin/env python3
"""Save burnt rice: practical three-step rescue keeping top layers fluffy and clean."""

import pathlib

ENTRY_TEXT = """1. Take the scorched pot off the heat and cover with a damp towel under the lid for five minutes.
2. Gently scoop only the top unburnt rice into a bowl with a spoon, leaving the bottom alone.
3. Fluff your rescued rice lightly to keep it separate and free of charred bits."""

def main():
    # Attempt to write to /output/entry.txt first
    output_dir = pathlib.Path("/output")
    target_path = output_dir / "entry.txt"
    
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target_path.write_text(ENTRY_TEXT, encoding="utf-8")
        print(f"Successfully wrote entry to {target_path}")
    except (PermissionError, OSError):
        # Fallback to local directory if /output is not writable
        fallback_path = pathlib.Path("entry.txt")
        fallback_path.write_text(ENTRY_TEXT, encoding="utf-8")
        print(f"Fallback: Successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
