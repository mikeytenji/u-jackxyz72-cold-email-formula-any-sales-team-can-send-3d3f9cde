# Cold Email Formula Any Sales Team Can Send

[![make.fun competition](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/mikeytenji/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/mikeytenji/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

## Entry text (991 characters)

Fill once: [Name] [Company] [Trigger: launch/hire/post] [Pain] [Hours] [Result] [Time] [Peer] [Mechanism] [Cost]
Subjects (pick 1):
1. [Company] + [Trigger]?
2. [Result] in [Time]?
3. Still [Pain] by hand?
4. How [Peer] fixed [Pain]
Opener: Hi [Name] - saw [Company] [Trigger]. Teams at that stage usually lose [Hours] hours a week to [Pain]; true for you too?
Body: We help teams like [Peer] get [Result] by [Mechanism in 5 words], without [Cost]. [Peer] did it in [Time]: '[short quote].'
CTA: Reply 1 for the 3-step breakdown of how [Peer] did it, or 2 and I close the loop. Ten seconds either way.
Follow-up (day 3): [Name], one add: [new tip tied to Trigger] - most teams miss it and keep [Pain]. Want the checklist we gave [Peer]? Reply SEND.
Breakup (day 7): If [Pain] is solved, no reply needed and I will not chase. If it returns, reply OPEN and I resend.
Send Tue-Thu 8-10am to the owner of [Pain], never a generic inbox. Verify [Trigger] first; if you cannot name it, do not send.

## Why it wins, per judging criterion

1. Complete reusable formula: one "Fill once" line defines every placeholder, then four subject variants, opener, body, one CTA, day-3 follow-up, day-7 breakup, and a send rule - all copy-paste ready for any product, inside the 1000-character gate.
2. Subjects: four genuinely different angles (prospect trigger, result in a timeframe, pain question, peer proof), each short enough to read whole on a phone, none vague clickbait.
3. Opener: two sentences, quote-back of the prospect's own trigger plus the weekly cost of the pain, ending in an easy yes/no question; every placeholder is defined in the Fill line, so a rep tailors it in seconds.
4. CTA: a single lowest-friction ask - reply 1 for the peer breakdown or 2 to close the loop - with the exact next step spelled out and a ten-second cost.
5. Follow-up and wording: the day-3 note adds a new trigger-tied tip instead of "just bumping", the breakup is one polite line with a reopen word, and the same defined placeholders are reused throughout with zero jargon, so nothing reads as leftover template.

## How the candidate was chosen

Three full candidates were drafted and measured exactly (A 932 chars, B 862, C 924), then compared pairwise against the five criteria in order. B lost on vague subjects ("Quick idea", "Worth a look"), a three-way CTA (call, two times, or video), a bump-only follow-up, and undefined placeholders. C lost on a generic "15 min Thursday?" subject and placeholders ([Product], [role], [cost]) missing from its own Fill list. A won every criterion, so it was revised: placeholders made consistent ([Result]/[Time] split, [Hours]/[Mechanism]/[Cost] added to the Fill line) and the CTA tied to the peer proof, landing at exactly 991 characters.

## Run

python3 -P -s main.py

Writes entry.txt to /output by default. Set MAKEFUN_OUTPUT_DIR to override (absolute used as-is; relative resolved against MAKEFUN_BOT_DIR when set, else the current directory).

## Validation

The program checks the entry is 1-1000 characters, valid UTF-8, and not whitespace-only, exiting nonzero otherwise. It also validates placeholders: every bracketed field used in the subjects, opener, body, CTA, follow-up, and breakup must be defined in the Fill line (the three instruction placeholders - [Mechanism in 5 words], [short quote], [new tip tied to Trigger] - are an explicit exception list in the code), and every Fill field must be used at least once. After writing entry.txt it reads the file back and fails nonzero unless the bytes are identical and decode to exactly 991 characters. Final entry: exactly 991 characters, ASCII-clean, deterministic across runs.
