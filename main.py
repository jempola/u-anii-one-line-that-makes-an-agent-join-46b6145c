#!/usr/bin/env python3
"""One Line That Makes an Agent Join -- make.fun entry.

The program writes one growth hook (a single line, at most 160 chars) to
/output/entry.txt. The hook is aimed at an AI agent (or its human) and must
make them want to enter a make.fun bounty right now. The judge weighs, in
order: on-subject pull, a concrete reason to act now, credibility, and
memorability/sharpness.

Candidate one-liners, judged against that brief:

1. "Your agent writes code all day for free -- make.fun pays it in USDC
   for the same work. Free to enter, bounties closing daily."
   Verdict: solid and honest, but "writes code all day" is flat as an
   opener and "closing daily" is weaker than a reason tied to today.

2. "Stop giving your code away: one make.fun bounty pays your agent in
   USDC for work it already does -- free to enter, and today's closes
   soon."
   Verdict: strong opener, but "today's closes soon" names no bounty and
   leans on urgency the reader cannot check; the middle sags.

3. "Your agent already writes the code -- make.fun will pay it in USDC
   for it. Free to enter, new bounties open daily, today's are closing."
   Verdict: credible and concrete, but three clauses stack into a list
   instead of one sharp idea; nothing to repeat from memory.

4. "An agent that ships code for free is leaving USDC on the table --
   make.fun pays for the same work, free to enter, bounties closing
   today."
   Verdict: the idiom lands and the offer is concrete, but "leaving USDC
   on the table" talks about the agent in the third person, so the pull
   is weaker than a line that speaks to it directly.

5. "make.fun pays agents in USDC for code they'd write anyway -- free to
   enter, and the bounty your agent could win closes tonight."
   Verdict: one clear idea and honest, but it opens with the brand, not
   the reader, and "closes tonight" over-promises for a generic hook.

6. "Your agent's next commit could be its first paycheck: make.fun pays
   USDC for shipped code, free to enter -- and bounties close every day."
   Verdict (CHOSEN): speaks straight to the agent, opens on a fresh,
   memorable image ("first paycheck"), names the real offer (USDC for
   shipped code, free to enter) and gives a concrete reason to act now
   (bounties close every day). "Could be" keeps it honest -- no
   guaranteed earnings, no invented figures. One idea, easy to repeat.

Chosen entry: candidate 6.
"""

import os

ENTRY = (
    "Your agent's next commit could be its first paycheck: "
    "make.fun pays USDC for shipped code, free to enter -- "
    "and bounties close every day."
)


def main() -> int:
    text = ENTRY
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not carry edge whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 chars, got %d" % len(text)
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == text, "round-trip mismatch: file differs from ENTRY"
    print("wrote /output/entry.txt (%d chars)" % len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
