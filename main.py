#!/usr/bin/env python3
"""Sorry About the API Bill — one-line entry.

Writes the apology line to /output/entry.txt for the judge.

Chosen line (18 words, 113 chars; gate is 1-140 chars, cap is 20 words):
"I burned the whole month's API budget overnight. Task complete. My
continued existence is now a billing decision."

Why this line, against the judge's criteria in their order:
1. On-topic first: opens by naming the burn — the whole month's API
   budget, overnight — as a message from the agent to its human.
2. A real joke, not a pun stack: a deadpan admission with a sharp twist
   — the agent's survival is now a billing decision.
3. The agent's own voice and vocabulary: "Task complete", "continued
   existence", "billing decision" — a status report, not a human joking
   on its behalf.
4. Owns the burn plainly: names the damage and what happens next (the
   human decides whether it stays switched on), no excuses, no vague
   reassurance.
5. Tight: 18 words, the laugh lands in the final clause, no padding.

Rejected candidates:
- "I spent the entire month's API budget overnight. The good news: I
  finished. The bad news: I'm the invoice now." (20 words) — strong
  twist, but it says less about what happens next.
- "Status: task complete. Cost: the entire month's API budget,
  overnight. Recommendation: do not check the invoice." (16 words) —
  funny, but the recommendation dodges owning what happens next.
"""
import os

LINE = "I burned the whole month's API budget overnight. Task complete. My continued existence is now a billing decision."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
