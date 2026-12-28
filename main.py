#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen -> /output/entry.txt"""
import os

SENTENCE = (
    "Simmer pork bones and scallions twelve hours, pour the milky broth over "
    "springy noodles, then lay on a jammy egg, charred chashu, and black garlic "
    "oil that melts into gold."
)

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(len(SENTENCE), "chars")
