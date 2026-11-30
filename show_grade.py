"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "0a4ec75d97efda68edf847e89ac537f0"
GRADE_HASH = "abb0543701fd096b092646ef2b91016f7f582959234f2217130606daee52c80b"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
