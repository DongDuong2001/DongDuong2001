"""Builds assets/activity.svg: contributions, grade and committers.top rank, as a card matching sections.py.

Runs daily from .github/workflows/activity.yml. Stdlib only.
Env: GITHUB_TOKEN (required), GH_USER (default DongDuong2001).
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from html import escape

from sections import card, cut

USER = os.environ.get("GH_USER", "DongDuong2001")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "activity.svg")
RED = "#E8112D"
HEAT = ["#17171b", "#4a0710", "#7a0b18", "#b00e22", RED]

QUERY = """query($login:String!){user(login:$login){
  followers{totalCount} pullRequests{totalCount} issues{totalCount}
  repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,first:100){nodes{stargazerCount}}
  contributionsCollection{totalCommitContributions totalPullRequestReviewContributions restrictedContributionsCount
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def graphql():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-activity"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors") or not body.get("data", {}).get("user"):
        sys.exit(f"GraphQL error: {body.get('errors')}")  # keep yesterday's SVG rather than write a broken one
    return body["data"]["user"]


def vn_rank():
    """Rank in committers.top Vietnam (all contributions), or None while unranked or unreachable."""
    try:
        req = urllib.request.Request(f"https://user-badge.committers.top/vietnam_private/{USER}.svg",
                                     headers={"User-Agent": "profile-activity"})
        with urllib.request.urlopen(req, timeout=20) as r:
            title = re.search(r"<title>(.*?)</title>", r.read().decode("utf-8", "replace"))
    except Exception:
        return None
    m = title and re.search(r"#\s*(\d+)", title.group(1))
    return int(m.group(1)) if m else None


def grade(commits, prs, issues, reviews, stars, followers):
    """Same weights and medians as github-readme-stats calculateRank (last-year commits, private counted)."""
    exp = lambda x: 1 - 2 ** -x
    logn = lambda x: x / (1 + x)
    parts = [(2, exp(commits / 250)), (3, exp(prs / 50)), (1, exp(issues / 25)),
             (1, exp(reviews / 2)), (4, logn(stars / 50)), (1, logn(followers / 10))]
    pct = (1 - sum(w * v for w, v in parts) / sum(w for w, _ in parts)) * 100
    for t, lvl in zip([1, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100], ["S", "A+", "A", "A-", "B+", "B", "B-", "C+", "C"]):
        if pct <= t:
            return lvl, pct
    return "C", pct


def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    i = len(counts) - 1
    if counts and counts[i] == 0:  # today may simply not have started yet
        i -= 1
    current = 0
    while i >= 0 and counts[i]:
        current, i = current + 1, i - 1
    return current, longest


def heat_level(c, q):
    if not c:
        return 0
    return 1 + sum(c > x for x in q)


def build(u, rank, today):
    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    commits = cc["totalCommitContributions"]
    reviews = cc["totalPullRequestReviewContributions"]
    private = cc["restrictedContributionsCount"]  # GitHub only exposes private work as one undivided count
    prs, issues = u["pullRequests"]["totalCount"], u["issues"]["totalCount"]
    stars = sum(n["stargazerCount"] for n in u["repositories"]["nodes"])
    followers = u["followers"]["totalCount"]
    lvl, pct = grade(commits + private, prs, issues, reviews, stars, followers)
    cur, longest = streaks(days)
    nz = sorted(d["contributionCount"] for d in days if d["contributionCount"])
    q = [nz[len(nz) * k // 4] for k in (1, 2, 3)] if nz else [0, 0, 0]

    def t(x, y, size, text, fill="#f4f4f5", weight=400, extra=""):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{extra}>{text}</text>'

    b = [card(1200, 370),
         t(36, 46, 13, "活動記録  //  CONTRIBUTIONS, LAST 12 MONTHS", RED, 700, ' letter-spacing="2"'),
         t(1164, 46, 13, f"Updated {today} UTC", "#71717a", 400, ' text-anchor="end"'),
         t(34, 114, 60, f"{cal['totalContributions']:,}", weight=800),
         t(36, 142, 14, "Public + private", "#71717a")]
    stats = [("Commits", f"{commits:,}"), ("Pull requests", f"{prs:,}"), ("Issues", f"{issues:,}"), ("Reviews", f"{reviews:,}"),
             ("Current streak", f"{cur} days"), ("Longest streak", f"{longest} days"), ("Private", f"{private:,}"),
             ("Best day", f"{max((d['contributionCount'] for d in days), default=0):,}")]
    for i, (k, v) in enumerate(stats):
        x, y = 330 + (i % 4) * 150, 78 + (i // 4) * 54
        b += [t(x, y, 13, k, "#71717a"), t(x, y + 24, 21, v, weight=700)]
    b += [f'<path d="{cut(956, 66, 208, 92, 18)}" fill="{RED}" fill-opacity=".12" stroke="{RED}"/>',
          t(976, 92, 13, "Grade", "#a1a1aa"), t(976, 140, 44, escape(lvl), weight=800),
          t(1144, 92, 13, f"top {pct:.0f}%", RED, 700, ' text-anchor="end"'),
          t(1144, 138, 14, f"VN #{rank}" if rank else "", "#a1a1aa", 600, ' text-anchor="end"')]
    # heatmap: last 53 weeks, stretched to the card width
    step = 1128 / 53
    for wi, w in enumerate(weeks[-53:]):
        for d in w["contributionDays"]:
            wd = dt.date.fromisoformat(d["date"]).isoweekday() % 7
            b.append(f'<rect x="{36 + wi * step:.1f}" y="{180 + wd * 22}" width="{step - 4:.1f}" height="18" '
                     f'fill="{HEAT[heat_level(d["contributionCount"], q)]}"/>')
    b += [t(36, 350, 13, f"{sum(1 for d in days if d['contributionCount'])} active days in the last year", "#71717a"),
          t(1040, 350, 13, "Less", "#71717a", extra=' text-anchor="end"'), t(1164, 350, 13, "More", "#71717a", extra=' text-anchor="end"')]
    b += [f'<rect x="{1048 + i * 16}" y="339" width="13" height="13" fill="{c}"/>' for i, c in enumerate(HEAT)]

    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 370" width="1200" height="370" role="img" '
            f'aria-label="GitHub activity: {cal["totalContributions"]:,} contributions in 12 months, grade {escape(lvl)}" '
            "font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif\">\n")
    return head + "\n".join(b) + "\n</svg>\n"


if __name__ == "__main__":
    assert grade(0, 0, 0, 0, 0, 0)[0] == "C" and grade(10**5, 10**4, 10**4, 10**4, 10**6, 10**6)[0] == "S"
    assert streaks([{"contributionCount": c} for c in [1, 1, 0, 1, 1, 1, 0]]) == (3, 3)
    svg = build(graphql(), vn_rank(), dt.datetime.now(dt.timezone.utc).date().isoformat())
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", os.path.normpath(OUT))
