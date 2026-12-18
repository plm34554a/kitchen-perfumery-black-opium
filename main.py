#!/usr/bin/env python3
"""Write a beginner inspired-by Black Opium perfume recipe."""

import os

ENTRY = """Inspired-by Black Opium (not the real formula): 20g batch (~24ml), 0.1g scale, cosmetic-grade only.
16.4g perfumer's alcohol (95% ethanol); 0.7g black coffee accord; 0.9g vanilla absolute (or vanillin 10% in DPG); 0.5g jasmine absolute 10% in DPG; 0.4g orange blossom absolute 10% in DPG; 0.4g pear accord; 0.1g pink pepper oil; 0.3g patchouli oil; 0.3g cedarwood oil.
Fragrance = 18%. Obey each supplier's skin-safe/IFRA maximum: if lower, cut that item, top up with alcohol.
Steps: gloves on, away from flame. In clean glass add vanilla, patchouli, cedar; then coffee, jasmine, orange blossom; then pear, pink pepper. Add alcohol slowly, stir 1 minute, funnel into a dark spray bottle, label/date.
Macerate 2-4 weeks cool and dark, shaking gently daily in week 1; rest 48 hours before use.
Safety: patch-test inner elbow, wait 24-48 hours; wash off/stop if red, itchy or burning. Avoid eyes, broken skin, ingestion; keep from children, heat, flame."""

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
