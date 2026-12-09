import os
import sys
from pathlib import Path

ENTRY = "Crisp-fry the raw noodle block in oil until golden, then pour in the seasoning, a splash of water, and let it bubble down into a glossy sauce that glazes every curl."

print(ENTRY)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
entry_path = output_dir / "entry.txt"
entry_path.write_text(ENTRY + "\n", encoding="utf-8")

written = entry_path.read_text(encoding="utf-8")
if written != ENTRY + "\n":
    print("error: entry.txt does not match ENTRY exactly", file=sys.stderr)
    sys.exit(1)
