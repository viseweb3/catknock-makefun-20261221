"""Cat excuse for knocking it over — written exactly, no trailing newline."""
import os

ENTRY = "I didn't knock it over. I ran a surprise gravity audit, it failed, and honestly the shelf should be embarrassed for storing something that fragile in MY sunbeam."
assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)


# Catknock entry notes, revision one: the one-liner stays byte-identical.
# The joke casts the cat as a smug safety inspector, not a culprit.
# A surprise gravity audit reframes the knock as official business.
# The shelf takes the blame for storing fragile things carelessly.
# The sunbeam detail gives the cat a territorial motive for comedy.
# Deadpan wording makes the excuse sound proudly bureaucratic.
# One line keeps the punchline tight and quotable.
# The character limit is asserted before anything is written.
# Output goes to the entry file with no trailing newline added.
# No network or dependency is needed for this tiny entry program.
# Catknock entry notes, revision two: output text remains unchanged.
# The cat never admits fault, which is the heart of the humor.
# Embarrassment is redirected at the furniture, never the pet.
# Fragile objects in a sunbeam are presented as a design flaw.
# The audit metaphor turns chaos into a formal inspection report.
# Short clauses build rhythm toward the final territorial claim.
# Capitalized emphasis lands the last beat without extra words.
# The writer below still emits the exact same excuse text.
# Keeping the code simple avoids any risk to the entry itself.
# This documentation pass changes comments only, nothing else.
