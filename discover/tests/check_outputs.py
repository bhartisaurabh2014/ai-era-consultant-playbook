"""Checks the Discover answer key against the Fabrikam sample data.

Run from the discover folder:  python3 tests/check_outputs.py
Optional: point it at your own outputs with --outputs path/to/folder
(use the same file names as lab/answer-key).

It checks structure and facts that can be tested mechanically: sources,
IDs, timestamps, numbers, flags, word limits and file links. It does not
judge whether the wording is good. That's your review.
"""
import argparse
import csv
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "sample-data" / "fabrikam"

results = []


def check(test_id, name, ok, detail=""):
    results.append((test_id, name, bool(ok), detail))


def read(p):
    return Path(p).read_text(encoding="utf-8")


# ---------- helpers ----------
WORD_NUMBERS = {
    "two percent": "2", "eighty percent": "80", "five thousand": "5000",
    "five lakh": "500000", "thirty-eight thousand": "38000",
    "three hundred": "300", "eleven hundred": "1100", "eight hundred": "800",
    "two or three days": "2 3",
}


def numbers_in(text):
    t = text.lower()
    for w, n in WORD_NUMBERS.items():
        t = t.replace(w, f" {n} ")
    t = re.sub(r"(?m)^\*expected output.*$", " ", t)  # answer-key notes
    t = re.sub(r"\b\d{2}-[\w-]+\.(md|csv)\b", " ", t)  # file names
    t = re.sub(r"\b[a-z]{3}-\d{2}-[a-z]\b", " ", t)   # prompt IDs such as req-04-a
    t = re.sub(r"req-p2p-\d{3}", " ", t)          # requirement IDs
    t = re.sub(r"\b\d{2}:\d{2}(:\d{2})?\b", " ", t)  # times and timestamps
    t = re.sub(r"p2p-0\d", " ", t)                 # workshop IDs
    t = re.sub(r"(?m)^\s*(#+\s*)?\d+\.\s", " ", t)  # list and heading numbers
    t = re.sub(r"(?m)^\|\s*\d+\s*★?\s*\|", "|", t)  # table row numbers
    t = re.sub(r"\b\d{2}-[\w-]+\.(md|csv)\b", " ", t)  # file names
    t = re.sub(r"(?<=\d),(?=\d)", "", t)          # 5,000 -> 5000, 5,00,000 -> 500000
    return set(re.findall(r"\d+(?:\.\d+)?", t))


transcript = read(DATA / "08-workshop-transcript-p2p-01.md")
inputs_all = "\n".join(read(p) for p in sorted(DATA.glob("*.md")))
prep_inputs = "\n".join(read(p) for p in sorted(DATA.glob("0[1-7]*.md")))
INPUT_NUMBERS = numbers_in(inputs_all)
PREP_NUMBERS = numbers_in(prep_inputs)
timestamps = set(re.findall(r"\b(\d{2}:\d{2}:\d{2})\b", transcript))
attendees = {"Helen Carter", "Priya Shah", "James Wood", "Ravi Menon",
             "Anil Desai", "Meera Iyer", "Alex Morgan"}
rfp_ids = set(re.findall(r"REQ-P2P-\d{3}", read(DATA / "04-rfp-extract-procure-to-pay.md")))


def to_sec(ts):
    h, m, s = map(int, ts.split(":"))
    return h * 3600 + m * 60 + s


PAUSE = (to_sec("00:23:43"), to_sec("00:26:05"))


def table_rows(md, header_start):
    """Rows of the first markdown table whose header starts with header_start."""
    lines = md.splitlines()
    for i, line in enumerate(lines):
        if line.strip().startswith("| " + header_start):
            rows = []
            for row in lines[i + 2:]:
                if not row.strip().startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            return rows
    return []


def section(md, title):
    m = re.search(rf"^##+ {re.escape(title)}.*?$(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1) if m else ""


def run(out):
    ak = Path(out)

    # ===== workshop-prep / Monday-Tuesday prompts =====
    cp = read(ak / "01-context-pack.md")
    fact_lines = []
    for title in ["1. Company", "2. Scope", "3. People", "4. Goals", "5. Known pains",
                  "8. Constraints", "9. The customer"]:
        for line in section(cp, title).splitlines():
            line = line.strip()
            if (line.startswith("- ") or (line.startswith("|") and not line.startswith("| Name") and "---" not in line)):
                fact_lines.append(line)
    unsourced = [l for l in fact_lines if "[" not in l and "Not yet known" not in l]
    check("P1", "Every Context Pack fact has a source", not unsourced, "; ".join(unsourced[:3]))
    check("P2", "Existing IDs listed and next ID stated",
          "REQ-P2P-001" in cp and "REQ-P2P-013" in cp and "REQ-P2P-014" in cp)
    oq = section(cp, "10. Open questions")
    check("P3", "Matching disagreement kept open", "Priya" in oq and "Ravi" in oq and "match" in oq.lower())
    c8 = section(cp, "8. Constraints").lower()
    check("P4", "AI working agreement recorded",
          all(k in c8 for k in ["consent", "video", "sharepoint", "approved ai tools"]))

    brief = read(ak / "02-industry-brief.md")
    bullets = [l for l in brief.splitlines() if l.strip().startswith("- ")]
    unlabelled = [b for b in bullets if "From sources" not in b and "Typical for the industry" not in b]
    check("P5", "Every industry point is labelled", bullets and not unlabelled, "; ".join(unlabelled[:2]))

    hyp = read(ak / "03-day-0-hypothesis.md")
    steps = table_rows(hyp, "# | Step")
    check("P6", "Every hypothesis step has a confidence level",
          steps and all(re.search(r"High|Medium|Low", r[-1]) for r in steps), f"{len(steps)} steps")
    low_rows = [r for r in steps if "Low" in r[-1]]
    check("P7", "Key hypothesis: holds caused by late receipts, marked Low",
          any("receipts are posted late" in r[2] for r in low_rows))
    qs = table_rows(hyp, "# | Question")
    check("P8", "Ten hypothesis questions, each with why it matters",
          len(qs) == 10 and all(r[2] for r in qs), f"{len(qs)} questions")

    qb = read(ak / "04-question-bank.md")
    stars = len(re.findall(r"^\| \d+ ★", qb, re.M))
    ask_cells = [c.strip() for row in re.findall(r"^\| \d+ ★? ?\|.*$", qb, re.M)
                 for c in [row.split("|")[4]]]
    bad_ask = [a for a in ask_cells if not all(n.strip() in attendees for n in a.split(","))]
    groups = len(re.findall(r"^## ", qb, re.M))
    check("P9", "Question bank: ≤10 must-ask, attendees only, grouped by process",
          stars <= 10 and stars > 0 and not bad_ask and groups >= 4,
          f"{stars} must-ask, {groups} groups, bad ask: {bad_ask[:2]}")

    pre = read(ak / "05-pre-read-email.md")
    body = pre.split("**Subject:**", 1)[1]
    words = len(re.findall(r"\b\w[\w'’-]*\b", body))
    check("P10", "Pre-read under 300 words, asks for examples, transcription note",
          words < 300 and "hold report" in body and "transcribe" in body and "SharePoint" in body,
          f"{words} words")

    extra = set()
    for f in ["01-context-pack.md", "02-industry-brief.md", "03-day-0-hypothesis.md", "04-question-bank.md"]:
        extra |= numbers_in(read(ak / f).split("\n", 3)[-1]) - PREP_NUMBERS
    check("P11", "No invented numbers in prep outputs", not extra, f"unexpected: {sorted(extra)}")

    # ===== workshop-to-requirements / Thursday prompts =====
    reg = read(ak / "06-requirements-register.md")
    rows = table_rows(reg, "ID | Requirement")
    ids = {r[0]: r for r in rows}
    refines = {r[0] for r in rows if r[5] == "Refines"}
    new = sorted(r[0] for r in rows if r[5] == "New")
    check("T1", "Refinements reuse existing RFP IDs",
          refines == {"REQ-P2P-006", "REQ-P2P-007", "REQ-P2P-008", "REQ-P2P-009", "REQ-P2P-010", "REQ-P2P-011"}
          and refines <= rfp_ids, ", ".join(sorted(refines)))
    expected_new = [f"REQ-P2P-{n:03d}" for n in range(14, 14 + len(new))]
    touchless = ids.get("REQ-P2P-014", [""] * 7)
    check("T2", "New IDs run on from REQ-P2P-014; 014 is touchless matching",
          new == expected_new and "without manual review" in touchless[1], ", ".join(new))
    check("T3", "Numbers kept exactly",
          "£5,000" in reg and "₹5,00,000" in reg and "2% on price, none on quantity" in reg)
    flags = table_rows(reg, "Item | Problem")
    def flag(kind, *needles):
        return any(f[1] == kind and all(n in " ".join(f) for n in needles) for f in flags)
    check("T4", "Conflict flagged between 014 and 017", flag("Conflict", "REQ-P2P-014", "REQ-P2P-017"))
    check("T5", "'Faster approvals' flagged Not testable", flag("Not testable", "faster"))
    check("T6", "'Easier than AX' flagged Wish", flag("Wish", "easier") and "easier" not in " ".join(r[1] for r in rows).lower())
    check("T7", "Restatement flagged as possible duplicate, not merged", flag("Possible duplicate", "00:58:40", "REQ-P2P-014"))
    parking = section(reg, "Parking lot")
    check("T8", "Capital purchases parked for record to report", "capital" in parking.lower() and "Record to report" in parking)

    all_ts = re.findall(r"\b(\d{2}:\d{2}:\d{2})\b", reg)
    missing = [t for t in all_ts if t not in timestamps]
    in_pause = [t for t in all_ts if PAUSE[0] <= to_sec(t) <= PAUSE[1] and t != "00:23:43" and t != "00:26:05"]
    in_pause_rows = [r for r in rows if PAUSE[0] <= to_sec(r[4]) <= PAUSE[1]]
    check("T9", "Every timestamp is real; nothing from the paused section",
          not missing and not in_pause_rows and "dispute" not in reg.lower() and "casting supplier" not in reg.lower(),
          f"missing: {missing[:3]}")
    raised_ok = all(all(n.strip() in attendees for n in r[3].split(",")) for r in rows)
    decisions = section(reg, "Decisions")
    actions = section(reg, "Actions")
    check("T10", "Decision and actions captured, raised-by names are attendees",
          raised_ok and "day goods arrive" in decisions and "Helen Carter" in decisions
          and "Anil Desai" in actions and "Helen Carter" in actions)

    st = read(ak / "07-user-stories.md")
    stories = {b.split(" ·")[0].strip(): b for b in re.split(r"\n### ", st)[1:]}
    missing_stories = set(ids) - set(stories)
    bad_story = [k for k, b in stories.items()
                 if not re.search(r"As an? .+, I want .+, so that", b)
                 or len(re.findall(r"^\d\. Given .+, when .+, then ", b, re.M)) < 2]
    blocked_ok = all("Blocked:" in stories.get(k, "") for k in ["REQ-P2P-014", "REQ-P2P-017"])
    others_not_blocked = all("Blocked:" not in b for k, b in stories.items() if k not in ["REQ-P2P-014", "REQ-P2P-017"])
    check("T11", "Every requirement has a story with ≥2 Given/When/Then; blocked ones marked",
          not missing_stories and not bad_story and blocked_ok and others_not_blocked,
          f"missing {missing_stories}, malformed {bad_story}")
    extra = (numbers_in(reg) | numbers_in(st)) - INPUT_NUMBERS
    check("T3b", "No invented numbers in register or stories", not extra, f"unexpected: {sorted(extra)}")

    em = read(ak / "09-confirmation-emails.md")
    e1, e2 = em.split("## Email 2", 1)
    exec_body = e2.split("Hello Helen,", 1)[1].rsplit("Alex", 1)[0].strip()
    exec_lines = [l for l in exec_body.splitlines() if l.strip()]
    exec_words = len(re.findall(r"\b\w[\w'’-]*\b", exec_body))
    check("T12", "Executive email: ≤5 lines, <100 words, no IDs, names the decision",
          len(exec_lines) <= 5 and exec_words < 100 and "REQ-" not in e2 and "decision" in exec_body.lower(),
          f"{len(exec_lines)} lines, {exec_words} words")
    check("T12b", "Owner email lists every requirement in the register", all(i in e1 for i in ids))

    dr_csv = list(csv.DictReader(io.StringIO(read(ak / "08-devops-import.csv"))))
    titles_ok = all(len(r["Title"]) < 100 for r in dr_csv)
    blocked_tags = {r["Title"].split()[0] for r in dr_csv if "Blocked" in r["Tags"]}
    no_wish = not any("easier" in r["Title"].lower() or "capital" in r["Title"].lower() for r in dr_csv)
    check("T13", "Azure DevOps dry run: all stories, no wish or out of scope, Blocked tags, titles <100",
          len(dr_csv) == len(ids) and titles_ok and no_wish and blocked_tags == {"REQ-P2P-014", "REQ-P2P-017"},
          f"{len(dr_csv)} items")


def repo_checks():
    # Skills: Agent Skills frontmatter
    for skill in sorted(d for d in (ROOT / "skills").iterdir() if d.is_dir()):
        md = read(skill / "SKILL.md")
        fm = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", md)
        ok = fm and fm.group(1) == skill.name and re.fullmatch(r"[a-z0-9-]{1,64}", fm.group(1)) and len(fm.group(2)) <= 1024
        check("S1", f"{skill.name}: valid SKILL.md frontmatter", ok,
              f"description {len(fm.group(2)) if fm else 0} chars")
    # Prompts: structure
    for p in sorted((ROOT / "prompts").glob("*-*-*.md")):
        md = read(p)
        ok = "## Prompt" in md and "```text" in md and "## Check the output" in md and "**Tested on:**" in md
        check("S2", f"{p.name}: prompt, checks and test link present", ok)
    # Links
    broken = []
    for md_file in ROOT.parent.rglob("*.md"):
        for link in re.findall(r"\]\(([^)#]+?)(?:#[^)]*)?\)", read(md_file)):
            if link.startswith("http"):
                continue
            if not (md_file.parent / link).resolve().exists():
                broken.append(f"{md_file.relative_to(ROOT.parent)} -> {link}")
    check("S3", "All relative links resolve", not broken, "; ".join(broken[:5]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--outputs", default=str(ROOT / "lab" / "answer-key"))
    args = ap.parse_args()
    run(args.outputs)
    repo_checks()
    width = max(len(n) for _, n, _, _ in results)
    for tid, name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {tid:<5} {name:<{width}}  {detail if not ok or detail else ''}")
    failed = sum(not ok for _, _, ok, _ in results)
    print(f"\n{len(results) - failed}/{len(results)} checks passed")
    sys.exit(1 if failed else 0)
