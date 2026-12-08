"""The first course: "From idea to first dollar". One lesson text, one exercise and how it is graded per lesson,
plus what each rubric level means.

Worked examples use invented numbers and say so; they show the method, not a claim about a real company.
`lesson KEY` prints one lesson, `rubric KEY` prints a rubric, `course --out course.html` writes the whole course
as one page.
"""

from __future__ import annotations

import html

LEVELS = {
    "analysis": {
        "insight": [
            "No conclusion, or the conclusion restates the question.",
            "A conclusion that would fit any business; nothing specific to this case.",
            "A clear, specific conclusion, but the obvious alternative is not considered.",
            "A specific conclusion that weighs at least one real alternative and says why it loses.",
            "As 3, and names what would change the conclusion and how to test it cheaply.",
        ],
        "evidence": [
            "No evidence, or evidence that cannot be checked.",
            "Opinions or one anecdote.",
            "At least three checkable sources (searches, listings, prices, interviews) with links or notes.",
            "As 2, numbers are used correctly (units, time period, sample size stated).",
            "As 3, and evidence that cuts against the conclusion is shown and dealt with.",
        ],
        "clarity": [
            "Hard to follow; the reader cannot tell what is being argued.",
            "The point is there but buried; long, or out of order.",
            "Readable in one pass; the conclusion comes first.",
            "As 2, under 600 words, with a table or list where it helps.",
            "As 3, and a stranger could act on it without asking a question.",
        ],
    },
    "ops": {
        "automation": [
            "Everything is done by hand each time.",
            "Some steps are scripted, but a person must start and watch each run.",
            "The main loop runs on a schedule or a trigger without a person.",
            "As 2, and failures are retried or routed to a person automatically.",
            "As 3, and a new step can be added without touching the others.",
        ],
        "reliability": [
            "No idea whether it worked yesterday.",
            "Works on the happy path; failures are silent.",
            "Failures are logged and someone is told the same day.",
            "As 2, and running a step twice does no harm (no double charge, no double email).",
            "As 3, and there is a written way to recover from the worst failure, tried at least once.",
        ],
        "cost_awareness": [
            "Costs are unknown.",
            "Monthly bills are known, but not per customer or per run.",
            "Cost per run or per customer is known.",
            "As 2, with a spending cap or alert on every paid service.",
            "As 3, and the cheapest adequate option was chosen on purpose, with the trade-off written down.",
        ],
    },
}

LESSONS = {
    "niche": {
        "goal": "Pick one group of buyers with a problem they already spend money or time on.",
        "text": [
            "A niche is a group of people you can name and reach, with a problem they already try to solve. "
            '"Small businesses" is not a niche; "independent physiotherapists who book patients by phone" is.',
            "Look for demand that already exists rather than demand you hope to create. Good signs: people pay "
            "for a clumsy solution today (spreadsheets, a freelancer, an old tool); they ask the same question "
            "in forums again and again; there are paid listings or ads for the problem.",
            "Three checks before you commit: can you reach 100 of these people in a week (where do they "
            "gather)? Do they already pay for something nearby (what, and how much)? Can you build a first "
            "version in two weeks?",
            "Talk to at least five of them. Ask about the last time the problem happened and what they did, "
            "not whether they would buy your idea: people are kind about ideas and honest about their past.",
        ],
        "example": (
            "Worked example (invented numbers): Sam looks at wedding photographers. Search shows a busy forum "
            "thread about chasing unpaid balances, three paid invoice templates on a marketplace at $15 to $29, "
            "and a Facebook group of 12,000 members. Four of five photographers Sam calls chased at least one "
            "late payment last season by hand. Niche: wedding photographers who invoice in instalments."
        ),
        "exercise": (
            "Write a one-page niche memo: who the buyers are, where you can reach 100 of them, what they pay for "
            "today, notes from five conversations, and your decision (go or drop) with the strongest reason "
            "against it."
        ),
        "grading": "Rubric: analysis (insight, evidence, clarity). A pass needs a weighted grade of 2.0.",
    },
    "landing": {
        "goal": "Put a page in front of real people and count who cares.",
        "text": [
            "A landing page tests one promise to one niche. It needs: a headline that names the buyer and the "
            "outcome, three lines on how it works, one call to action (join the waitlist, pre-order, book a "
            "call), and a way to count visits and sign-ups.",
            "Ship it in a day with any site builder; the tool does not matter. What matters is that the call to "
            "action asks for something: an email is a weak signal, a pre-order or a booked call is a strong one.",
            "Send traffic you can name: post where your niche gathers, message people you spoke to, reply to "
            "threads about the problem. Count visitors and actions per source so you know what worked.",
        ],
        "example": (
            "Worked example (invented numbers): Sam's page says \"Get paid on time for every wedding: instalment "
            'invoices that chase themselves." Posts in two photographer groups bring 140 visitors in four days; '
            "11 join the waitlist and 2 book a call. The group posts, not the page design, did the work."
        ),
        "exercise": "Publish a landing page and bring at least 100 visitors to it. Hand in the link and the counts.",
        "grading": "Proof of work: visitors of at least 100, from your analytics.",
    },
    "seo": {
        "goal": "Choose search pages that bring buyers for months, not a spike.",
        "text": [
            "Search traffic compounds because a page that ranks keeps bringing visitors without new effort. "
            "It is slow: expect weeks to months before a new site ranks for anything competitive.",
            'Start from the questions your niche types when they have the problem ("how to ask a client for a '
            "late payment\"), not from your product's name. Each page answers one question better than what "
            "ranks today: check the current top results and write what they miss.",
            "Programmatic pages (one template, many variations, such as one page per city or per tool) work only "
            "when each page has data a person would find useful. Thin pages that only swap a word tend to be "
            "ignored by search engines or hurt the site.",
            "Measure with a search console: impressions first, then clicks, then sign-ups from search.",
        ],
        "example": (
            "Worked example (invented numbers): Sam lists 30 questions from forum threads, groups them into 8 "
            "pages, and checks the current top results. Five are answered well already; three are answered by "
            "old posts with no template. Sam writes those three first, each with a free downloadable template."
        ),
        "exercise": (
            "Write an SEO plan: 20 questions your buyers search, the 5 pages you will write first and why, what "
            "the current top result misses for each, and how you will measure it in 60 days."
        ),
        "grading": "Rubric: analysis (insight, evidence, clarity). A pass needs a weighted grade of 2.0.",
    },
    "social": {
        "goal": "Build an audience by showing the work as you do it.",
        "text": [
            "Building in public means sharing what you are building, what you learned and the numbers, often. "
            "People follow progress and specifics more than announcements.",
            "Post where your buyers are, which may not be the platform founders use. Mix: what you shipped, a "
            "lesson with a number, a question to the audience, and help given freely in replies.",
            "Replies to others grow an account faster than posts into silence early on. Be useful in other "
            "people's threads, then post your own.",
            "Track followers gained and, more important, visits and sign-ups from each post.",
        ],
        "example": (
            "Worked example (invented numbers): Sam posts twice a week for a month: the waitlist count, a "
            "screenshot of the invoice reminder, a mistake (a reminder sent at 3 a.m.), and answers to ten "
            "photographers' questions. Followers go from 40 to 130; the mistake post brings the most sign-ups."
        ),
        "exercise": "Post about your build for 30 days and gain at least 50 followers. Hand in the account link and counts.",
        "grading": "Proof of work: followers_gained of at least 50.",
    },
    "paid": {
        "goal": "Test paid ads with a budget you can afford to lose.",
        "text": [
            "Ads buy speed, not product-market fit. Run them only once a page converts visitors from free "
            "channels, otherwise you pay to learn that the page does not work.",
            "Set the budget and the stop rule before you start: for example, stop if cost per sign-up is above "
            "what a customer is worth to you over a year.",
            "Test one change at a time (audience, then message, then page) with enough clicks to tell a "
            "difference; a handful of clicks proves nothing.",
        ],
        "example": (
            "Worked example (invented numbers): Sam spends $100 on ads to photographers: 210 clicks, 6 sign-ups, "
            "$16.67 per sign-up. If one in three sign-ups pays $12 a month for a year, a sign-up is worth $48: "
            "keep going, then test a second message."
        ),
        "exercise": (
            "Write an ad test plan: budget, stop rule, what a customer is worth and how you worked it out, the "
            "first three tests in order, and the result if you ran it."
        ),
        "grading": "Rubric: analysis. Elective: not needed to graduate.",
    },
    "pricing": {
        "goal": "Set a price from what the outcome is worth to the buyer, not from your costs.",
        "text": [
            "Start from value: what does the problem cost the buyer today, in money or hours? A price that is a "
            "small share of that is easy to accept.",
            "Check the alternatives they already pay for, then pick where you sit: cheaper and simpler, or "
            "dearer and better for a specific group.",
            "Tiers let different buyers choose: a basic plan, the one you expect most to pick, and one for the "
            "biggest customers. Charge by the unit that grows with the value (invoices sent, seats, projects).",
            "Ask for money early. Pre-orders or paid pilots tell you more than any survey.",
        ],
        "example": (
            "Worked example (invented numbers): a photographer loses about 6 hours and one late payment a season "
            "chasing balances. Templates cost $15 to $29 once; a full studio suite costs $40 a month. Sam picks "
            "$12 a month for up to 20 clients and $24 for unlimited, and asks the 11 waitlist sign-ups to pre-pay "
            "a year at a discount: 3 do."
        ),
        "exercise": (
            "Write a pricing memo: the buyer's cost of the problem, the alternatives and their prices, your "
            "tiers and the unit you charge by, and the result of asking at least five people to pay."
        ),
        "grading": "Rubric: analysis (insight, evidence, clarity). A pass needs a weighted grade of 2.0.",
    },
    "checkout": {
        "goal": "Take money reliably: checkout, trials and failed payments.",
        "text": [
            "Use a payment provider's hosted checkout (Stripe Checkout, for example) rather than building card "
            "forms: it handles card security rules, tax settings and payment methods for you.",
            "A free trial with a card up front tends to bring fewer but more serious sign-ups than one without; "
            "pick on purpose and measure both trial starts and trial-to-paid.",
            "Payments fail: cards expire or are declined. Turn on the provider's automatic retries and reminder "
            "emails (dunning) so a failed renewal does not quietly become a lost customer.",
            "Listen for the provider's webhooks (payment succeeded, failed, subscription cancelled) to switch "
            "access on and off, and make the handler safe to run twice for the same event.",
        ],
        "example": (
            "Worked example (invented numbers): Sam launches Stripe Checkout with a 14-day trial and card up "
            "front. Of 25 trial starts, 10 become paying customers. One renewal fails on an expired card; the "
            "automatic reminder email recovers it two days later."
        ),
        "exercise": "Take real sign-ups through a working checkout: at least 10. Hand in the count from your payment dashboard.",
        "grading": "Proof of work: signups of at least 10.",
    },
    "agents": {
        "goal": "Hand the repeating work to software and agents without losing control.",
        "text": [
            "List the jobs you do every week (support replies, onboarding emails, reports, invoices). For each: "
            "how often, how long, and what goes wrong if it is done badly.",
            "Automate the frequent, low-risk jobs first. Keep a person on anything that moves money, makes "
            "promises to customers or deletes data, at least until it has run correctly for a while.",
            "Every automated job needs: a trigger, a log of what it did, an alert when it fails, a cost you know "
            "per run, and a way to run it again safely.",
            "Write down the cheapest option that is good enough, and when you would upgrade.",
        ],
        "example": (
            'Worked example (invented numbers): Sam spends 4 hours a week answering "how do I add a second '
            'instalment?". An AI support agent drafts answers from the help pages; Sam approves them for two '
            "weeks, then lets it send answers it marks as confident. Cost: about $0.02 per reply. Refund "
            "requests still go to Sam."
        ),
        "exercise": (
            "Automate one weekly job end to end and write a one-page runbook: trigger, what it does, logs, "
            "alerts, cost per run, how to rerun it, and what stays manual and why."
        ),
        "grading": "Rubric: ops (automation, reliability, cost awareness). A pass needs a weighted grade of 2.0.",
    },
    "capstone": {
        "goal": "Earn the first dollar from a stranger, and run the business without you in every step.",
        "text": [
            "The capstone joins everything: a niche, a page, a channel that brings visitors, a price, a working "
            "checkout and at least one automated job.",
            "The test is simple and strict: at least $1 of revenue from someone who is not a friend or family "
            "member, shown in your payment dashboard.",
            "Hand in a short operating note with it: what runs on its own, what still needs you, and what it "
            "costs to run each month.",
        ],
        "example": (
            "Worked example (invented numbers): Sam's first stranger pays $12 after finding the instalment "
            "template page from search. The operating note shows reminders, receipts and support drafts running "
            "on their own, $9 a month of running costs, and refunds still handled by hand."
        ),
        "exercise": "Earn revenue of at least $1 from a stranger and hand in the dashboard proof and your operating note.",
        "grading": "Proof of work: revenue_usd of at least 1, and rubric: ops for the operating note.",
    },
}


def lesson_text(key: str, title: str = "") -> str:
    if key not in LESSONS:
        raise ValueError(f"no lesson {key!r}; see curriculum")
    l = LESSONS[key]
    paras = "\n\n".join(l["text"])
    head = f"{title}\n{'=' * len(title)}\n\n" if title else ""
    return (
        f"{head}Goal: {l['goal']}\n\n{paras}\n\n{l['example']}\n\nExercise: {l['exercise']}\n\n"
        f"How it is graded: {l['grading']}\n"
    )


def rubric_text(key: str, weights: dict) -> str:
    if key not in LEVELS:
        raise ValueError(f"no rubric {key!r}; one of {sorted(LEVELS)}")
    out = [f"Rubric: {key}"]
    for crit, levels in LEVELS[key].items():
        out.append(f"\n{crit} (weight {weights.get(crit, 0):.0%})")
        out += [f"  {i}: {d}" for i, d in enumerate(levels)]
    out.append("\nGrade = the weighted sum of the levels (0 to 4). A lesson passes at 2.0.")
    return "\n".join(out)


def course_html(lessons, rubrics) -> str:
    """The whole course as one page: lessons in order, then the rubrics."""
    esc = html.escape
    parts = []
    for l in lessons:
        c = LESSONS[l.key]
        body = "".join(f"<p>{esc(p)}</p>" for p in c["text"])
        parts.append(
            f'<section id="{esc(l.key)}"><h2>{esc(l.title)}</h2><p class="meta">{esc(l.module)}'
            f"{'' if l.required else ' · elective'}</p><p><b>Goal:</b> {esc(c['goal'])}</p>{body}"
            f'<p class="ex">{esc(c["example"])}</p><p><b>Exercise:</b> {esc(c["exercise"])}</p>'
            f"<p><b>How it is graded:</b> {esc(c['grading'])}</p></section>"
        )
    for key, r in rubrics.items():
        rows = "".join(
            f"<tr><th>{esc(crit)} ({r.criteria[crit]:.0%})</th>"
            + "".join(f"<td>{esc(d)}</td>" for d in levels)
            + "</tr>"
            for crit, levels in LEVELS[key].items()
        )
        parts.append(
            f"<section><h2>Rubric: {esc(key)}</h2><table><tr><th></th>"
            + "".join(f"<th>{i}</th>" for i in range(5))
            + f"</tr>{rows}</table></section>"
        )
    toc = "".join(f'<li><a href="#{esc(l.key)}">{esc(l.title)}</a></li>' for l in lessons)
    return (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" '
        'content="width=device-width, initial-scale=1"><title>From idea to first dollar</title><style>'
        "body{font:17px/1.6 Georgia,serif;max-width:720px;margin:32px auto;padding:0 18px;color:#1d232a}"
        "h1,h2,th,.meta{font-family:system-ui,sans-serif}h2{margin-top:40px}.meta{color:#5b6670;font-size:14px}"
        ".ex{background:#f3f5f2;padding:12px 14px;border-radius:6px}table{border-collapse:collapse;font-size:14px;"
        "font-family:system-ui,sans-serif}td,th{border:1px solid #d6dbe0;padding:6px;vertical-align:top;text-align:left}"
        "</style></head><body><h1>From idea to first dollar</h1><p>Nine lessons, each ending in something you ship "
        "or write. Worked examples use invented numbers to show the method.</p><ol>"
        + toc
        + "</ol>"
        + "".join(parts)
        + "</body></html>"
    )
