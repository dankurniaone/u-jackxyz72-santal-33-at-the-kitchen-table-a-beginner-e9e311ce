import os

ENTRY = """Santal 33-inspired, not the original: warm sandalwood, cool iris, dry leather.
100g batch. Try 10g first: divide every gram amount by 10.
Top: cardamom oil 0.60g. Heart: violet accord 1.20g, iris/orris accord 2.40g, papyrus accord 1.60g.
Base: sandalwood oil/accord 6.00g, cedarwood oil 3.20g, leather accord 1.50g, ambrox (ambroxan) 2.00g.
Perfumer's alcohol 81.50g. Total 100.00g.
Weigh alcohol into a clean glass jar. Stir in ambrox until dissolved, then base, heart, cardamom last. Cap, label with the date, keep dark. Shake gently daily for 3 days, then twice a week. Macerate 14 days, cure 7 more, then bottle. Filter only if cloudy.
Three sniff checkpoints on paper strips: Day 0 cardamom sparkle, Day 3 iris/violet powder, Day 14 sandalwood/leather drydown. Note what changed; adjust only the next batch.
Patch test first: one drop inside the elbow, wait 24-48 hours, use wider only if skin stays calm. Flammable. Keep from eyes, broken skin, children. Check supplier/IFRA limits first.
"""

def write_entry():
    targets = []
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        targets.append(os.path.join(out, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass

if __name__ == "__main__":
    write_entry()
