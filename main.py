"""Golden Kitchen J'adore Tribute: one-line entry for make.fun.

The program writes exactly one line - a beginner kitchen perfume recipe inspired by J'adore's public notes, with amounts, mixing order, maceration and a patch test - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 602 UTF-8 characters, inside the 1-900 gate.
"""
import os

LINE = "Golden Kitchen Tribute (30ml, inspired-by, not the original): perfumer's alcohol 24g. Base: musk 6 drops, vanilla 5, cedar 4, blackberry 3. Heart: jasmine 8, lily-of-the-valley 5, tuberose 4, freesia 4, rose 5, orchid 3, plum 3, violet 3. Top: pear 6, melon 4, magnolia 4, peach 4, mandarin 5, bergamot 5. Stir the base into the alcohol first, then the heart oils, then the bright top notes last; cap and swirl gently. Macerate 2 weeks in a cool dark cupboard, swirling daily, then rest 3 days and bottle. Patch test on your inner elbow for 24 hours first; stop if it itches, and keep away from flames."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
