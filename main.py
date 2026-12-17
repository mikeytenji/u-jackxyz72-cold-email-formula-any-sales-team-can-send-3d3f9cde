"""Entry for Cold Email Formula Any Sales Team Can Send.

Writes the entry text (1-1000 characters) to
/output/entry.txt: a copy-paste cold email formula with
four subject options, a personalized opener, a proof body,
one reply-word CTA and a day-3 follow-up.

The rescue formula reads like an email a rep would
actually send, not a bracket inventory. Placeholders appear
only where the prospect, pain, peer and result genuinely
change, and the same fields repeat from subject to
follow-up so filling once fills everywhere. The single
reply-word CTA keeps friction near zero, and the follow-up
earns its place with a tip plus a polite exit. Revised
after a first read: "No call, no deck" stays, because
naming what the reply does not commit the prospect to is
what makes SEND feel safe to send.
"""

import os

LINES = [
    "Subject options:",
    "1. [Company] + [trigger]: quick idea",
    "2. Cutting [pain] at [Company]",
    "3. How [peer] fixed [pain]",
    "4. [Name], worth 20 seconds?",
    "Hi [Name] - saw [Company] just [trigger]. Most [role] teams at that stage lose [hours] hrs/week to [pain]. True for you too?",
    "We help teams like [peer] [result] by [mechanism], without [usual cost]. [Peer] did it in [timeframe].",
    "Worth a look? Reply SEND and I will share the 3-step breakdown. No call, no deck.",
    "- [Your name]",
    "Follow-up (day 3): [Name], one useful add: [specific tip]. Most teams miss it and keep [pain]. Want the checklist we gave [peer]? Reply SEND. If [pain] is handled, reply CLOSE and I will stop.",
]

ENTRY = chr(10).join(LINES)


def validate(text):
    """Check the entry text obeys the 1-1000 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 1000:
        raise ValueError("entry text must be 1-1000 characters")
    return text


def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
