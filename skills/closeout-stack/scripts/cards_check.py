#!/usr/bin/env python3
"""Check the '## Cards' section of a handoff file: every card has its five fields filled.

  cards_check.py FILE [FILE...]   exit 0 complete, 1 something missing, 2 could not read
  cards_check.py --selftest

It cannot know which tasks are open, so it prints the card names: compare them with your open work."""
import re, sys

FIELDS = ["owner", "due", "steps", "why", "done signal"]
KEY = re.compile(r"^[\s>|*_-]*(Owner|Due|Steps|Why|Done signal)[*_]*\s*:[*_]*\s*(.*)$", re.I)
# Blank, a leftover template mark, or a bare filler word. "not recorded, ask X" is a real answer and passes.
EMPTY = re.compile(r"\W*((tbd|unknown|n/?a)\b.*|(todo|none)(\s+(yet|later|today|tomorrow|soon|still|pending|for|now|so|far))*|\{.*\})?\W*", re.I)
MARK = re.compile(r"<(?!https?:)[^<>@]+>", re.I)  # a template mark such as <who>, anywhere in the value; <@sam> is a real handle


def problems(text):
    """Return (card names, problems)."""
    # Ignore a '## Cards' heading inside a code block: that is a sample, not the section.
    text = re.sub(r"^```.*?^```", lambda b: re.sub(r"^## ", "", b[0], flags=re.M), text, flags=re.S | re.M)
    m = re.search(r"^## Cards\b[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return [], ["no '## Cards' section"]
    if len(re.findall(r"^## Cards\b", text, re.M)) > 1:
        return [], ["more than one '## Cards' section; keep one and correct it in place"]
    none = re.search(r"^\s*No open tasks\.?\s*$", m[1], re.I | re.M)
    cards, cur, last, titled = [], None, None, False  # titled: this card has a '### ' heading
    for line in m[1].splitlines():
        k = KEY.match(line)
        if k:
            n = k[1].lower()
            if cur is None or (n in cur[1] and not titled):
                cur = ("(no title)", {}); cards.append(cur)
            cur[1][n] = (cur[1].get(n, "") + " " + k[2]).strip(); last = n
        elif re.match(r"^### ", line) or (not titled and re.match(r"^\*\*[^*]+\*\*\s*$", line)):
            titled = line.startswith("#")
            cur = (line.strip("#* ").strip(), {}); cards.append(cur); last = None
        elif not line.strip():
            last = None  # a blank line ends the field
        elif cur and last:
            cur[1][last] += " " + line.strip()
    bad = [f"card '{name[:60]}' needs {', '.join(miss)}" for name, f in cards
           if (miss := [x for x in FIELDS if EMPTY.fullmatch(f.get(x, "")) or MARK.search(f.get(x, ""))])]
    if none:
        return [], ["it says 'No open tasks' and also has other text"] if m[1].strip() != none[0].strip() else []
    return [c[0] for c in cards], bad or ([] if cards else ["the section has no cards; write 'No open tasks.' if that is true"])


def selftest():
    card = "### A\nOwner: x\nDue: 12/30\nSteps:\n- one\nWhy: Sam asked\nDone signal: merged\n"
    for text, ok in [("## Cards\n" + card, True), ("## Cards\nNo open tasks.\n", True),
                     ("## Cards\n" + card.replace("12/30", "not recorded, ask Sam"), True), ("## Cards\n" + card.replace("12/30", "TBD later"), False),
                     ("## Cards\n" + card.replace("- one", "- one\n**Note**\n- Due: part one first"), True), ("# x\n", False), ("## Cards\n\n## Next\n", False),
                     ("## Cards\n" + card.replace("12/30", "TBD"), False), ("## Cards\n" + card.replace("Why: Sam asked\n", ""), False),
                     ("## Cards\n" + card + card.replace("### A", "### B").replace("x\n", "{one}\n"), False),
                     ("## Cards\n" + card.replace("12/30", "not recorded, ask <who>"), False),
                     ("## Cards\n" + card.replace("12/30", "\n\nNotes: waiting"), False), ("## Cards\n" + card + "## Cards\n" + card, False),
                     ("## Cards\n" + card.replace("- one", "TODO comments in auth.py get resolved"), True),
                     ("## Cards\n" + card.replace("Owner: x", "Owner: <@sam>"), True),
                     *[("## Cards\n" + card.replace("12/30", v), False) for v in ("TBD later today", "unknown yet", "N/A for now", "TBD for Friday", "N/A for release")],
                     ("## Cards\nNo open tasks until Sam approves the send.\n", False),
                     ("## Cards\nNo open tasks.\n" + card, False), ("## Cards\n" + card.replace("12/30", "todo tomorrow"), False),
                     ("## Cards\nNo open tasks.\n### B\nOwner: x\n", False), ("```\n## Cards\n" + card + "```\n", False)]:
        assert (not problems(text)[1]) is ok, text
    print("selftest PASS")


def main(paths):
    if paths == ["--selftest"]:
        return selftest() or 0
    if not paths:
        print(__doc__); return 2
    worst = 0
    for p in paths:
        try:
            names, bad = problems(open(p, encoding="utf-8").read())
        except (OSError, UnicodeDecodeError) as e:
            print(f"UNREADABLE {p}: {e}"); worst = 2; continue
        for b in bad:
            print(f"FAIL {p}: {b}")
        if bad:
            worst = max(worst, 1)
        else:
            print(f"PASS {p}: {len(names)} cards" + "".join(f"\n  - {n}" for n in names))
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
