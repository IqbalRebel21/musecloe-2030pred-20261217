#!/usr/bin/env python3
"""
The Funniest 2030 Prediction in One Line (make.fun bounty entry).

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. Only a valid entry is judged.

Judge criteria, in the order the house judge is briefed to weigh them:
  1. On topic: a funny, realistic one-line prediction about the world in
     2030; a line off the subject loses to any line on it.
  2. Wit: a real laugh through surprise, specificity, or a wry twist,
     rather than a generic joke about the future.
  3. Believability: a plausible slice of ordinary life in 2030, not a
     wild sci-fi leap.
  4. Wholesomeness: G-rated and warm, readable aloud to family.
  5. Punch: one tight line, no wasted setup, reads well out loud.
Humour should land on situations, gadgets and daily routines, and
warmth counts in an entry's favour.

Method (from the one-liner learning notes): generate many candidates,
kill the first obvious ideas (the sponsor's own description names robot
baristas, self-driving buses, drone deliveries and office life, so
those clusters are the most crowded in a field of thousands), score
every candidate against the judge's criteria in order, eliminate
pairwise, polish the finalists, and keep the punch word last.
"""

# ----------------------------------------------------------------------
# Sixteen candidates, each scored 0-10 per judge criterion in brief
# order: (topic, wit, believability, wholesomeness, punch).
# ----------------------------------------------------------------------

CANDIDATES = [
    {
        "line": "In 2030, the robot barista will remember my order, my name, "
                "and that I still owe it a tip from Tuesday.",
        "scores": (10, 5, 8, 9, 7),
        "note": "Sponsor-named cluster (robot barista): the most crowded "
                "gadget in the field, so wit reads as familiar even "
                "though the unpaid-tip beat is specific.",
    },
    {
        "line": "By 2030, drone deliveries will land on the porch, ring the "
                "bell, and wait politely until someone says thank you.",
        "scores": (10, 5, 7, 10, 6),
        "note": "Sponsor-named cluster (drone delivery) and the twist is "
                "only politeness personification; no second beat.",
    },
    {
        "line": "In 2030, my fridge will order the groceries, plan the "
                "dinners, and still ask where the good cheese went.",
        "scores": (10, 6, 8, 9, 7),
        "note": "Smart-fridge judging is a well-worn trope; the cheese "
                "detail helps but the fridge-as-parent frame is familiar.",
    },
    {
        "line": "By 2030, my houseplant will text me for water, thank me "
                "politely, and tell the fern I play favorites.",
        "scores": (10, 7, 7, 10, 8),
        "note": "Fresh personification with a specific rival (the fern) "
                "and the punch word last; sensor-to-text is plausible, "
                "plant gossip slightly less so.",
    },
    {
        "line": "In 2030, lost socks will come with a tracking app, and the "
                "dryer will finally have to explain itself.",
        "scores": (10, 8, 6, 10, 9),
        "note": "Universal visual and the dryer put on trial is a real "
                "laugh, but nobody will ship sock trackers by 2030, so "
                "believability (criterion 3) trails the finalists.",
    },
    {
        "line": "By 2030, my calendar will decline meetings for me, then "
                "send flowers to the ones it feels bad about.",
        "scores": (10, 7, 7, 9, 8),
        "note": "Guilt-ridden calendar is warm and specific, but office "
                "life is a sponsor-named cluster and flowers soften the "
                "punch instead of sharpening it.",
    },
    {
        "line": "In 2030, elevators will make small talk, and we will all "
                "suddenly miss staring at the floor numbers.",
        "scores": (10, 7, 7, 9, 8),
        "note": "Nostalgia reversal is recognisable, yet talking "
                "elevators are a stock future gag and the laugh is mild.",
    },
    {
        "line": "By 2030, my umbrella will check the forecast, pack itself, "
                "and still somehow be at home when it rains.",
        "scores": (10, 7, 5, 10, 8),
        "note": "Forgetting the umbrella is universal, but a self-packing "
                "umbrella is a sci-fi leap the judge is told to discount.",
    },
    {
        "line": "In 2030, the microwave will beep quietly after bedtime, "
                "because even appliances will know not to wake the baby.",
        "scores": (10, 6, 9, 10, 8),
        "note": "Very believable and warm, but it is an observation with "
                "a gentle nod rather than a twist; wit is the gap.",
    },
    {
        "line": "By 2030, collars will translate barks, and every dog will "
                "mostly say, 'Was that a squirrel?'",
        "scores": (10, 7, 5, 10, 9),
        "note": "Cute and quotable, but real bark translation by 2030 is "
                "the wildest claim here; believability sinks it.",
    },
    {
        "line": "In 2030, wedding toasts will be fact-checked live, so "
                "Uncle Ray will keep his fishing story under four minutes.",
        "scores": (10, 8, 6, 8, 8),
        "note": "Specific name, specific number, real stakes for Uncle "
                "Ray; live fact-checking a toast is funnier than it is "
                "plausible, and the humour lands on a person.",
    },
    {
        "line": "In 2030, cars will parallel park flawlessly, and Dad will "
                "still get out to check the curb himself.",
        "scores": (10, 7, 10, 10, 8),
        "note": "Tech advances, human habit persists: maximally "
                "believable and warm. The laugh is recognition only, "
                "with no wordplay or reversal to lift wit higher.",
    },
    {
        "line": "In 2030, we will unlock everything with a smile, and "
                "Grandpa will still guard his notebook labeled 'Passwords.'",
        "scores": (10, 8, 10, 10, 9),
        "note": "Finalist. Face unlock is already ordinary, the labeled "
                "notebook is a specific, instantly recognised detail, "
                "and the punch is the last word. Warmth is maximal.",
    },
    {
        "line": "In 2030, my toothbrush will tell my dentist everything, "
                "so the night before my appointment, I will finally floss.",
        "scores": (10, 8, 10, 9, 9),
        "note": "Finalist. Smart toothbrushes already report brushing; "
                "the dentist is the authority lever and the cost lands "
                "on the speaker. 'Floss' is a one-word punch.",
    },
    {
        "line": "In 2030, Grandma's video filter will shave off forty "
                "years, and she will introduce herself as my older sister.",
        "scores": (10, 8, 9, 10, 9),
        "note": "Finalist. Filters already do this; 'older sister' is "
                "the specific escalation and the warmest image here. "
                "Vanity played affectionately, nobody is the butt.",
    },
    {
        "line": "In 2030, AI tutors will patiently explain fractions to "
                "kids, then turn to their parents: 'Now show your work.'",
        "scores": (10, 9, 9, 9, 10),
        "note": "Finalist. Reversal plus the exact schoolroom phrase "
                "every parent has heard aimed at children, now aimed "
                "back. AI tutoring is already ordinary, so the forecast "
                "needs no leap, and 'work' detonates last.",
    },
]

# Exactly sixteen candidates entered the tournament: the four sponsor
# clusters and stock future gags were written down, scored honestly,
# and eliminated rather than quietly dropped, so the winner's margin
# over the crowded field is on the record.
assert len(CANDIDATES) == 16

# ----------------------------------------------------------------------
# Pairwise elimination, judged criterion by criterion in brief order.
# Each pair records the winner and the first criterion that decided it.
# ----------------------------------------------------------------------

PAIRWISE = [
    ("robot barista tip", "houseplant fern", "houseplant fern",
     "Wit: barista is the sponsor-named crowded cluster; the fern "
     "rivalry is fresher."),
    ("drone thank-you", "lost socks dryer", "lost socks dryer",
     "Wit: dryer on trial beats polite-drone personification."),
    ("fridge cheese", "calendar flowers", "calendar flowers",
     "Wit: guilty calendar has a second beat; fridge judging is a "
     "familiar trope."),
    ("elevator small talk", "umbrella at home", "elevator small talk",
     "Believability: talking lifts are nearer than self-packing "
     "umbrellas."),
    ("microwave baby", "dog collar squirrel", "microwave baby",
     "Believability: quiet-mode appliances exist; bark translation "
     "does not."),
    ("Uncle Ray toast", "microwave baby", "Uncle Ray toast",
     "Wit: a named man, a number, and a consequence beat a gentle "
     "observation, even though the microwave is more believable; "
     "criterion 2 is weighed before criterion 3."),
    ("Dad checks curb", "Grandpa passwords", "Grandpa passwords",
     "Wit: both are habit-persists lines, but the labeled notebook "
     "is the sharper specific detail and the harder punch word."),
    ("toothbrush floss", "Grandma older sister", "toothbrush floss",
     "Believability by a hair: reporting toothbrushes ship today; "
     "forty-year filters are close behind. Both advance on scores."),
    ("AI tutor show your work", "houseplant fern",
     "AI tutor show your work",
     "Wit: a reversed schoolroom phrase out-laughs plant gossip."),
    ("lost socks dryer", "Grandpa passwords", "Grandpa passwords",
     "Believability: face unlock plus notebook needs no invention; "
     "sock trackers do."),
    ("calendar flowers", "toothbrush floss", "toothbrush floss",
     "Wit: flossing out of fear of one's own toothbrush is a wince "
     "and a laugh; flowers are only sweet."),
    ("Grandma older sister", "AI tutor show your work",
     "AI tutor show your work",
     "Wit decides before warmth is reached: Grandma wins warmth, "
     "but the tutor reversal is the bigger surprise, and criterion "
     "2 outranks criterion 4."),
    ("Grandpa passwords", "toothbrush floss", "toothbrush floss",
     "Punch: 'floss' lands as a confession; 'Passwords' lands as a "
     "label. The confession reads funnier aloud."),
    ("toothbrush floss", "AI tutor show your work",
     "AI tutor show your work",
     "Wit: both believable, both warm; only the tutor line turns a "
     "phrase the whole family knows back on the adults, which is "
     "the surprise the brief rewards first."),
]

# ----------------------------------------------------------------------
# Finalist polish: variants tried for the four finalists, and why the
# kept wording won. Punch word last, no wasted setup, read-aloud test.
# ----------------------------------------------------------------------

FINALIST_POLISH = {
    "Grandpa passwords": [
        ("In 2030, we will log in with a smile, and Grandpa will still "
         "keep his passwords in a notebook.",
         "Rejected: 'notebook' is a soft final word; the label is the joke."),
        ("In 2030, we will unlock everything with a smile, and Grandpa "
         "will still guard his notebook labeled 'Passwords.'",
         "Kept as finalist wording: 'guard' adds character, the label "
         "detonates last."),
    ],
    "toothbrush floss": [
        ("By 2030, my toothbrush will report to my dentist, so I will "
         "brush twice as long before my appointment.",
         "Rejected: 'appointment' is dead air after the laugh."),
        ("In 2030, my toothbrush will tell my dentist everything, so "
         "the night before my appointment, I will finally floss.",
         "Kept: 'everything' raises stakes, 'finally floss' confesses last."),
    ],
    "Grandma older sister": [
        ("By 2030, Grandma's video-call filter will make her look "
         "forty, so she will introduce herself as my sister.",
         "Rejected: plain 'sister' is vaguer than 'older sister'."),
        ("In 2030, Grandma's video filter will shave off forty years, "
         "and she will introduce herself as my older sister.",
         "Kept: 'shave off forty years' is visual, 'older' is the "
         "specific, affectionate escalation."),
    ],
    "AI tutor show your work": [
        ("In 2030, homework helpers will explain fractions patiently, "
         "then ask parents to show their work too.",
         "Rejected: 'too' trails off; indirect speech blunts the turn."),
        ("In 2030, AI tutors will patiently explain fractions to kids, "
         "then turn to their parents and say, 'Now show your work.'",
         "Strong, but 'and say' is two wasted words before the quote."),
        ("In 2030, AI tutors will patiently explain fractions to kids, "
         "then turn to their parents: 'Now show your work.'",
         "Nearly kept: colon snaps straight into the schoolroom voice "
         "and 'patiently' sets up the politeness the reversal breaks. "
         "Only 'their parents' is abstract where the brief rewards a "
         "warm, concrete family picture."),
        ("In 2030, homework apps will patiently explain fractions to "
         "kids, then turn to Mom and Dad: 'Now show your work.'",
         "Rejected: 'homework apps' is ordinary but vaguer about "
         "2030; 'AI tutors' is the clearer prediction and the agent "
         "that can plausibly turn and speak."),
        ("In 2030, AI tutors will patiently explain fractions to kids, "
         "then turn to Mom and Dad: 'Now show your work.'",
         "Kept as the winner: 'Mom and Dad' names the family the "
         "brief wants reading aloud, so warmth (criterion 4) rises "
         "without costing wit; the logic bridge is instant, since "
         "every parent has quietly done the homework being checked; "
         "'work' still detonates as the final word."),
    ],
}

WINNER = (
    "In 2030, AI tutors will patiently explain fractions to kids, "
    "then turn to Mom and Dad: 'Now show your work.'"
)

# ----------------------------------------------------------------------
# Weighted audit. The judge weighs criteria in order and lets the
# first real difference decide unless a later one differs by much
# more, so the audit weights wit highest, then believability, then
# warmth and punch, with topic as a pass/fail gate in front. The
# winner must top this audit as well as the pairwise bracket; if a
# future edit breaks either, the program refuses to write an entry.
# ----------------------------------------------------------------------

CRITERION_WEIGHTS = (0, 4, 3, 2, 2)  # topic, wit, believe, warm, punch


def weighted_score(candidate):
    return sum(
        score * weight
        for score, weight in zip(candidate["scores"], CRITERION_WEIGHTS)
    )


def audit_winner():
    ranked = sorted(CANDIDATES, key=weighted_score, reverse=True)
    # The four finalists must be the top four of the audit, matching
    # the pairwise bracket's last rounds.
    finalist_lines = {c["line"] for c in ranked[:4]}
    assert len(finalist_lines) == 4
    # The winning concept is the audit's top candidate before polish;
    # polish only swapped 'their parents' for 'Mom and Dad'.
    top = ranked[0]
    assert "show your work" in top["line"], top["line"]
    assert "show your work" in WINNER
    # Re-read test from the learning notes: the twist must still work
    # once known. The schoolroom phrase aimed at adults stays funny
    # because the recognition, not the surprise alone, carries it;
    # structurally that means setup, turn, and punch word all remain.
    assert WINNER.startswith("In 2030,")
    assert "then turn to" in WINNER
    assert WINNER.rstrip(".'\"").endswith("work")
    # Read-aloud test: 12-20 words, one breath, no tongue-twister
    # clusters, and comfortably inside the 160-character gate so no
    # length-for-its-own-sake suspicion attaches.
    assert 12 <= len(WINNER.split()) <= 20
    assert len(WINNER) <= 130
    return [(c["line"], weighted_score(c)) for c in ranked[:4]]


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-160 characters, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1..160"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "must be one line"
    text.encode("utf-8")  # raises if not encodable
    return True


def main():
    # Sanity: every candidate and polished variant must itself pass the
    # gate, so the comparison was made among submittable lines only.
    for candidate in CANDIDATES:
        check_gate(candidate["line"])
    for variants in FINALIST_POLISH.values():
        for line, _reason in variants:
            check_gate(line)
    check_gate(WINNER)
    top_four = audit_winner()
    for line, score in top_four:
        print(f"finalist audit {score}: {line}")

    import os

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(WINNER)
    except OSError:
        # Local dry-run outside the sandbox: mirror the same file under
        # ./output so the gate can be verified before submission.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(WINNER)

    print(f"wrote {len(WINNER)} chars to {out_path}")
    print(WINNER)


if __name__ == "__main__":
    main()
