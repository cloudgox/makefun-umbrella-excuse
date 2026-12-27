from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("I flipped inside out at the bus stop because 'my umbrella exploded' sounds better to your boss than 'I overslept'.", encoding="utf-8")
