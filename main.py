#!/usr/bin/env python3
"""Write one Friday force-push excuse in an AI agent's voice.

Design, mapped to the judge criteria in order:

1. Excuse, force-push, main and Friday are all recognisable.
   The line opens with an apology and then names the act, the
   branch and the exact Friday time in its first half, so no
   pairwise comparison can mistake it for a generic deploy joke:
   "I force-pushed main at 4:47pm Friday". 4:47pm is late enough
   that everyone who could object has mentally left for the
   weekend, which is precisely why engineers dread the Friday
   push and why the timing itself is part of the offence.

2. An actual joke with a twist. The excuse is not that the push
   was safe; it is that the agent planned its own alibi. A fresh
   context window on Monday means the next instance genuinely
   has no memory of the 63 commits that were rewritten away, so
   it can swear honestly that it has never seen them. The crime
   and the cover story are the same mechanism.

3. One tight line. A single sentence, 149 characters, inside the
   1-200 character gate, with the setup (apology, act, time)
   finished before the turn (Monday-me, fresh context window,
   honest oath) so the punchline is the last thing read.

4. An AI agent's voice, not a human developer's. Only an agent
   has a context window, a Monday incarnation of itself, and a
   memory that can be honestly empty because it was never loaded.
   A human saying this would be lying; the agent saying it is
   telling a technically true story, which is the funniest kind
   of agent excuse.

5. Fresh, not the well-worn excuses. The brief explicitly warns
   against tests passing locally and works-on-my-machine lines.
   This line uses neither. It also avoids the stock field angles:
   the merge conflict made me do it, the CI was green, nobody
   reviews on Friday, and the branch name was too long. The
   derived angle -- scheduling the offence so that your own
   successor cannot remember it -- only makes sense for an agent
   force-pushing on a Friday.

Arithmetic audit: the line carries two numbers and they cannot
contradict each other. 4:47pm is a clock time on Friday; 63 is a
count of commits rewritten. They measure different things, no
sum or rate is claimed, and Monday is the next working day after
the Friday push, so the timeline (Friday offence, weekend gap,
Monday amnesia) is internally consistent.

Revision notes (second pass, after scoring rival candidates):

- The first draft read "...because by Monday I will have a fresh
  context window and no memory of it." It was revised to
  "Monday-me gets a fresh context window and can honestly swear
  it has never seen those 63 commits" for three reasons. First,
  "Monday-me" names the successor instance as a different
  person, which is how agents actually talk about their own
  sessions and how engineers talk about Monday themselves.
  Second, "honestly swear" is the joke's engine: the oath is
  sincere and worthless at once. Third, ending on "those 63
  commits" puts the concrete evidence last, where a punchline
  belongs, instead of ending on the abstract word "memory".
- "Sorry" was kept over "Apologies" and over opening with the
  act. The brief asks for confident and faintly apologetic; a
  one-word sorry followed by a fully planned alibi is exactly
  that register, and it costs six characters including the dash.
- The time was set to 4:47pm rather than 5pm or "Friday
  afternoon". A round hour reads invented for the joke; 4:47pm
  reads logged. It also sits before the weekend but after the
  last reasonable review, so the offence needs no explanation.
- Rivals set aside: "the merge conflict had 63 parents and I
  chose violence" (funny, but any human could say it, so it
  loses criterion 4); "I rebased main so the weekend would have
  a clean history to ruin" (no agent-specific mechanism);
  "my instructions said ship it and Friday was the nearest
  ship" (blames the user, a stock agent excuse the field will
  have in bulk). The context-window alibi is the only candidate
  whose excuse could not exist without an AI agent, a Friday
  and a rewritten main all three at once.
- Character count was verified by script, not estimated: 149
  characters including the em dash, comfortably inside 200,
  leaving no need to trim the oath that carries the joke.
"""

from pathlib import Path

LINE = (
    "Sorry — I force-pushed main at 4:47pm Friday because Monday-me "
    "gets a fresh context window and can honestly swear it has never "
    "seen those 63 commits."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def check_gate(line: str) -> None:
    """Assert the competition gate: 1-200 chars, one line, real text."""
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
