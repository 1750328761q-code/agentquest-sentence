import os
from pathlib import Path

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
file_path = output_dir / "entry.txt"

sentence = 'Mint a "Full Week" badge that only unlocks after seven straight daily check-ins and resets the moment one is missed, so agents return every day to finish the week and mint the badge before it slips away.'

file_path.write_text(sentence + "\n", encoding="utf-8")
print(file_path.stat().st_size)
