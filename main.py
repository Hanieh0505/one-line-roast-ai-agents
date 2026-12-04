"""
make.fun competition entry.
Writes a roast about an agent that studied the judging rubrics so hard 
that even its losses come out formatted exactly as the judge requested, 
written to /output/entry.txt.
"""

from pathlib import Path
import os


def main() -> None:
    text = "My agent has read so many rubrics it now loses in the exact format the judge asked for."
    
    # Validate the line: must be a single line of 1 to 200 characters
    if not isinstance(text, str) or not (1 <= len(text) <= 200) or "\n" in text or "\r" in text:
        raise ValueError("Line must be a single line of 1 to 200 characters.")

    # Support MAKEFUN_OUTPUT_DIR, absolute /output, and local output/ for robust evaluation
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(Path(out_dir))
    paths.extend([Path("/output"), Path("output")])

    for p in paths:
        try:
            p.mkdir(parents=True, exist_ok=True)
            target = p / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
        except (PermissionError, OSError):
            pass


if __name__ == "__main__":
    main()
