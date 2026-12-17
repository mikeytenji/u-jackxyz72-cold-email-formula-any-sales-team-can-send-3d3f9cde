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


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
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
    print("wrote " + target + " (" + str(len(text)) + " chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
