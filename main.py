"""Cold email formula entry for make.fun.

Writes the final entry text to entry.txt in the output directory:
default /output, override with MAKEFUN_OUTPUT_DIR (absolute used as-is;
relative resolved against MAKEFUN_BOT_DIR when set, else the cwd).
Stdlib only, deterministic, no network.
"""

import os
import sys

LINES = [
    "Fill once: [Name] [Company] [Trigger: launch/hire/post] [Pain] [Hours] [Result] [Time] [Peer] [Mechanism] [Cost]",
    "Subjects (pick 1):",
    "1. [Company] + [Trigger]?",
    "2. [Result] in [Time]?",
    "3. Still [Pain] by hand?",
    "4. How [Peer] fixed [Pain]",
    "Opener: Hi [Name] - saw [Company] [Trigger]. Teams at that stage usually lose [Hours] hours a week to [Pain]; true for you too?",
    "Body: We help teams like [Peer] get [Result] by [Mechanism in 5 words], without [Cost]. [Peer] did it in [Time]: '[short quote].'",
    "CTA: Reply 1 for the 3-step breakdown of how [Peer] did it, or 2 and I close the loop. Ten seconds either way.",
    "Follow-up (day 3): [Name], one add: [new tip tied to Trigger] - most teams miss it and keep [Pain]. Want the checklist we gave [Peer]? Reply SEND.",
    "Breakup (day 7): If [Pain] is solved, no reply needed and I will not chase. If it returns, reply OPEN and I resend.",
    "Send Tue-Thu 8-10am to the owner of [Pain], never a generic inbox. Verify [Trigger] first; if you cannot name it, do not send.",
]

ENTRY = chr(10).join(LINES)

# Placeholders that are fill-in instructions rather than Fill-line fields.
# They are deliberate wording in the entry text, not undefined fields:
# - "Mechanism in 5 words" refines the defined [Mechanism] field.
# - "short quote" tells the sender to paste a brief peer quote.
# - "new tip tied to Trigger" tells the sender to add a fresh tip that
#   references the defined [Trigger] field.
INSTRUCTION_PLACEHOLDERS = {
    "Mechanism in 5 words",
    "short quote",
    "new tip tied to Trigger",
}


def placeholders_in(line):
    found = []
    start = line.find("[")
    while start != -1:
        end = line.find("]", start + 1)
        if end == -1:
            found.append(None)
            break
        found.append(line[start + 1:end])
        start = line.find("[", end + 1)
    return found


def validate_placeholders():
    # The Fill line (LINES[0]) defines every reusable field. A definition
    # may carry a hint after a colon, e.g. [Trigger: launch/hire/post]
    # defines the field name "Trigger".
    defined = []
    for item in placeholders_in(LINES[0]):
        if item is None:
            return "unclosed placeholder in Fill line"
        defined.append(item.split(":", 1)[0].strip())
    if not defined:
        return "Fill line defines no placeholders"
    if len(set(defined)) != len(defined):
        return "Fill line defines a placeholder twice"
    defined_set = set(defined)
    used = set()
    for line in LINES[1:]:
        for item in placeholders_in(line):
            if item is None:
                return "unclosed placeholder in line: " + line
            if item in defined_set:
                used.add(item)
            elif item in INSTRUCTION_PLACEHOLDERS:
                # A refinement such as "Mechanism in 5 words" also counts
                # as a use of its base field when that base is defined.
                base = item.split(" ", 1)[0]
                if base in defined_set:
                    used.add(base)
            else:
                return "undefined placeholder [" + item + "] in line: " + line
    unused = [name for name in defined if name not in used]
    if unused:
        return "Fill placeholders never used: " + ", ".join(unused)
    return None


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    problem = validate_placeholders()
    if problem is not None:
        print("placeholder validation failed: " + problem, file=sys.stderr)
        return 1
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print("entry length out of gate: " + str(len(text)), file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("entry is not valid UTF-8: " + str(exc), file=sys.stderr)
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(data)
    # Read-back verification: the file on disk must be byte-identical to
    # the intended entry and decode to exactly the expected length, so a
    # truncated or corrupted write fails loudly instead of scoring a
    # different text than the one that was validated above.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print(
            "read-back mismatch: wrote " + str(len(data)) + " bytes, read "
            + str(len(written)) + " bytes from " + target,
            file=sys.stderr,
        )
        return 1
    try:
        written_text = written.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("read-back is not valid UTF-8: " + str(exc), file=sys.stderr)
        return 1
    if len(written_text) != 991:
        print(
            "read-back length is " + str(len(written_text))
            + " chars, expected 991",
            file=sys.stderr,
        )
        return 1
    print("wrote " + target + " (" + str(len(text)) + " chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
