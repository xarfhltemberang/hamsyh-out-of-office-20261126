"""Write the funniest one-line out-of-office reply to /output/entry.txt.

The joke: a perfectly ordinary away message that takes one fresh turn —
the sender's inbox has been left in the care of their cat, who has already
deleted the reader's email. It lands on the first read, needs no signature
or explanation, reads like a message a real person would gladly switch on,
and stays well inside the 160-character gate with no trailing newline.
"""

import os

ENTRY = "I'm out of office until Monday. My cat is handling my inbox — she's already deleted your email."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
