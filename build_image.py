#!/usr/bin/env python3
"""news-image-20261203: one image summing up Thursday 3 December 2026.

Renders an illustrated front page: masthead naming the day, a drawn hero
scene for the lead story, and a four-column digest of 38 verified stories
grouped by region, each with a source tag. Contexts are editorially
compressed to complete short sentences - nothing is truncated mid-thought.
Build-time only (Pillow); the server runs main.py, which copies the
rendered entry.png. Deterministic: fixed layout, no randomness, no clocks.
"""
import hashlib
import io
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W = H = 1024

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


PAPER = (248, 245, 236)
INK = (26, 26, 40)
GRAY = (105, 100, 90)
RULE = (40, 40, 55)

# region -> (header colour, [(headline, context, source), ...])
# Hero story (Kyiv) is drawn separately and is NOT repeated in the digest.
REGIONS = [
    ("EUROPE", (43, 88, 168), [
        ("GERMANY SUMMONS RUSSIAN ENVOY", "Berlin summons Russia's ambassador after Wednesday's bombardment of Kyiv damages the German embassy.", "Reuters"),
        ("DENMARK JOINS FRENCH DETERRENT", "Denmark signs an agreement to join France's nuclear deterrence force; French forces stay independent.", "Reuters"),
        ("SERBIA CRYPTO-LAUNDERING ARRESTS", "Serbian police arrest two Russians accused of running an illegal crypto laundering network.", "AP"),
        ("FRANCE VOTES ON HAITI DEBT", "The National Assembly votes 134-0 to create a joint committee with Haiti on the 1825 independence indemnity.", "The Haitian Times"),
        ("ROSEBANK DECISION PUT BACK", "Britain delays the Rosebank oil field decision into the new year as the government splits over the project.", "Carbon Brief"),
        ("FAKE CALL ROW OVER KALININGRAD", "Russia summons the British and French envoys over a fake Burnham-Macron call that London and Paris reject.", "BBC News"),
        ("UK FLU ADMISSIONS SURGE 80%", "Flu hospital admissions in Britain surge nearly 80 percent in a week as winter pressure builds on the NHS.", "BBC News"),
    ]),
    ("MIDDLE EAST", (184, 134, 11), [
        ("GAZA FORCE SET TO DEPLOY", "An international stabilisation force could send its first 500 troops into Gaza within 60 days, the force's commander says.", "AP"),
        ("HOUTHI MISSILE OVER RIYADH", "Saudi forces intercept a Houthi missile aimed at downtown Riyadh; falling debris injures at least four people.", "AFP"),
        ("SYRIAN OFFICERS KILLED IN SAUDI", "Four senior Syrian officers, including the navy's commander, are killed in a Houthi attack in Saudi Arabia.", "AP"),
        ("WINTER STORMS FLOOD GAZA TENTS", "Heavy rain and wind flood more than 20,000 tents across Gaza, leaving displaced families exposed.", "Gaza Media Office"),
        ("UN: 1,700 DEAD IN 'CEASEFIRE'", "A UN official says nearly 1,700 Palestinians were killed during Gaza's 13 months of so-called ceasefire.", "UN"),
    ]),
    ("AFRICA", (198, 96, 20), [
        ("224 DIE IN ATLANTIC BOAT HORROR", "A Senegal migrant boat bound for Spain capsized off Nouadhibou, Mauritania: 224 of 395 aboard died, 171 survived.", "BBC"),
        ("ETHIOPIA TURNS PRESIDENTIAL", "Parliament approves a shift to a presidential system; PM Abiy Ahmed plans to take the presidency in April 2027.", "Reuters"),
        ("DRONE STRIKE HITS UN GUESTHOUSE", "A drone strike hits a United Nations guesthouse in Nyala, South Darfur, as Sudan's civil war grinds on.", "UN News"),
    ]),
    ("SOUTH ASIA", (178, 34, 90), [
        ("INDIA VOTES FOR 850-SEAT HOUSE", "The Rajya Sabha passes bills 177-65 to expand the Lok Sabha from 543 to 850 seats and reserve a third for women.", "Reuters"),
        ("NEPAL DECLARES 3,915 DEAD", "Nepal declares 3,915 people who vanished in August's floods to be dead, so families can claim compensation.", "ITV News"),
    ]),
    ("EAST ASIA", (15, 118, 110), [
        ("KIM WRAPS UP CHINA STATE VISIT", "Kim Jong Un ends the first state visit to China by a North Korean leader since 1982, after tea with Xi Jinping.", "Reuters"),
        ("EX-FIRST LADY'S JAIL TERM UPHELD", "South Korea's Supreme Court upholds a five-year bribery sentence for former first lady Kim Keon Hee.", "AP"),
    ]),
    ("NORTH AMERICA", (30, 64, 175), [
        ("NVIDIA CHIEF FACES THE SENATE", "Nvidia CEO Jensen Huang tells a Senate hearing he believes the firm's AI chips are being smuggled to China.", "Al Jazeera"),
        ("CANADA TO MISS 2030 TARGET", "Prime Minister Mark Carney concedes Canada will miss its 2030 climate target as Bill C-39 clears the Commons.", "CBC News"),
        ("SALESFORCE SLIDES ON RESULTS", "Salesforce shares fall after quarterly results disappoint Wall Street, adding to a jittery week for tech stocks.", "Investopedia"),
    ]),
    ("LATIN AMERICA", (4, 120, 87), [
        ("HAITI FORCES RETAKE CARREFOUR", "Haitian police and coast guard, backed by Salvadoran troops, retake a power plant and coast guard HQ in Carrefour.", "Miami Herald"),
        ("GONZALEZ HEADS HOME TO VENEZUELA", "Opposition leader Edmundo Gonzalez announces he is returning to Venezuela from exile in Spain.", "The Straits Times"),
        ("MEXICO ARRESTS FOUR MAYORS", "Mexican authorities arrest four municipal presidents in the State of Mexico in an anti-corruption campaign.", "Bloomberg"),
    ]),
    ("CLIMATE & ENVIRONMENT", (46, 125, 50), [
        ("WORLD CROSSES 2C MONTH", "November 2026 averaged 2.05C above pre-industrial levels, the first month ever over 2C, Copernicus data show.", "Copernicus"),
        ("EL NINO 'STRONGEST ON RECORD'", "The UN weather agency says this El Nino is the strongest ever recorded and warns damage will persist into 2027.", "WMO"),
        ("MORE FOOD, YET HUNGER PERSISTS", "Farm output rose 62 percent from 2000 to 2024, yet 645 million people still went hungry, the FAO reports.", "FAO"),
    ]),
    ("SCIENCE & TECH", (86, 70, 140), [
        ("NSA URGES POST-QUANTUM SHIFT", "The NSA and eight tech giants urge an urgent move to post-quantum encryption; bitcoin sinks to a two-year low.", "Investopedia"),
        ("EU ACCUSES META OVER SCAM ADS", "The European Commission finds Meta may have failed to tackle fraudulent advertising on Facebook and Instagram.", "EU Commission"),
    ]),
    ("ECONOMY & MARKETS", (120, 72, 20), [
        ("DOW'S SEVEN-DAY RUN ENDS", "The Dow slips 0.20 percent to 51,157, ending a seven-day run, as Wall Street ends flat before Friday's jobs report.", "Motley Fool"),
        ("OIL SLIDES AS GOLD LEAPS", "Brent crude falls 2.5 percent to $92.94 on a US stockpile build, while gold futures jump 2.5 percent to about $3,771.", "Saxo"),
        ("JOBLESS CLAIMS AT 1969 LOW", "US jobless claims fall to 181,000, the lowest since May 1969, as traders price in a Fed rate hike on 9 December.", "US Labor Dept"),
    ]),
    ("SPORT", (160, 40, 40), [
        ("BOURNEMOUTH STAY PERFECT", "Three substitutes score as Bournemouth come from behind to win 3-1 at Sparta Prague in the Europa League.", "BBC Sport"),
        ("SINDAROV HOLDS GUKESH IN GENEVA", "Challenger Javokhir Sindarov draws game eight of the world chess title match to lead champion Gukesh 5-3.", "Chess.com"),
    ]),
    ("PACIFIC & POLAR", (0, 105, 140), [
        ("FIJI DECLARES DROUGHT DISASTER", "Fiji declares a state of national disaster over unprecedented drought as the super El Nino grips the Pacific.", "Le Monde"),
        ("POLAR STAR SAILS FOR McMURDO", "The US icebreaker Polar Star heads south to McMurdo Station to keep Antarctica's research season supplied.", "US Coast Guard"),
    ]),
]

HERO = ("EUROPE", "MISSILE HITS KYIV MALL",
        "A Russian ballistic missile strikes the Oasis shopping centre in Kyiv's Obolon district, killing four people and wounding 26 on a third straight day of attacks on the capital.",
        "Reuters")

SOURCES_LINE = ("Sources: Reuters · AP · AFP · BBC News · BBC Sport · Al Jazeera · Bloomberg · CBC News · Carbon Brief · Chess.com · "
                "Copernicus · EU Commission · FAO · Gaza Media Office · Investopedia · ITV News · Le Monde · Miami Herald · "
                "Motley Fool · Saxo · The Haitian Times · The Straits Times · UN News · US Coast Guard · US Labor Dept · WMO")


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_hero_scene(img, x0, y0, w, h):
    """Flat vector scene: Kyiv skyline, the Oasis mall, a missile streak."""
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(38, 48, 74))
    for bx, bw, bh in [(8, 34, 62), (52, 26, 84), (250, 30, 70), (288, 22, 52)]:
        bh = min(bh, h - 8)
        d.rectangle([x0 + bx, y0 + h - bh, x0 + bx + bw, y0 + h], fill=(58, 70, 98))
    mx, my, mw, mh = x0 + 78, y0 + h - 58, 168, 58
    d.rectangle([mx, my, mx + mw, my + mh], fill=(196, 178, 140))
    d.rectangle([mx, my, mx + mw, my + 14], fill=(120, 160, 190))
    for i in range(7):
        d.rectangle([mx + 10 + i * 22, my + 24, mx + 24 + i * 22, my + 44], fill=(90, 110, 130))
    d.rectangle([mx, my + mh - 8, mx + mw, my + mh], fill=(150, 60, 40))
    sx, sy = x0 + w - 26, y0 + 10
    ex, ey = mx + mw - 30, my + 2
    d.line([sx, sy, ex, ey], fill=(240, 200, 90), width=5)
    d.line([sx, sy, ex + 6, ey + 8], fill=(235, 120, 60), width=3)
    d.ellipse([ex - 12, ey - 10, ex + 14, ey + 12], fill=(240, 170, 70))
    d.ellipse([ex - 7, ey - 6, ex + 8, ey + 6], fill=(250, 230, 170))
    for cx, cy, r in [(ex + 16, ey - 16, 10), (ex + 30, ey - 24, 13), (ex + 46, ey - 30, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(105, 108, 118))
    d.rectangle([x0, y0 + h - 6, x0 + w, y0 + h], fill=(24, 28, 44))


def render(fh_size=13, fh_lh=16, fc_size=12, fc_lh=14):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16

    # ---------- masthead ----------
    d.text((M, 8), "T H E   W O R L D   I N   O N E   D A Y", font=F(FB, 14), fill=GRAY)
    d.text((M, 26), "Thursday 3 December 2026", font=F(FB, 42), fill=INK)
    d.line([M, 80, W - M, 80], fill=RULE, width=3)
    d.text((M, 87), "38 stories  ·  12 regions  ·  28 sources  —  the day's world news, as reported on the day",
           font=F(FR, 14), fill=(70, 66, 60))
    d.line([M, 110, W - M, 110], fill=RULE, width=1)

    # ---------- hero ----------
    hy = 120
    draw_hero_scene(img, M, hy, 300, 100)
    hx = M + 314
    d.rectangle([hx, hy, hx + 86, hy + 22], fill=(43, 88, 168))
    d.text((hx + 8, hy + 4), "EUROPE", font=F(FB, 13), fill=(255, 255, 255))
    d.text((hx + 96, hy + 3), "THE DAY'S LEAD STORY", font=F(FB, 13), fill=(178, 34, 60))
    yy = hy + 28
    for ln in wrap(d, HERO[1], F(FB, 25), W - M - hx):
        d.text((hx, yy), ln, font=F(FB, 25), fill=INK)
        yy += 29
    for ln in wrap(d, HERO[2], F(FR, 14), W - M - hx):
        d.text((hx, yy + 2), ln, font=F(FR, 14), fill=(52, 50, 46))
        yy += 18
    d.text((hx, yy + 5), "— " + HERO[3].upper(), font=F(FB, 11), fill=GRAY)
    d.line([M, hy + 112, W - M, hy + 112], fill=RULE, width=1)

    # ---------- digest: story-granularity flow into 4 columns ----------
    fh, fc, fs = F(FB, fh_size), F(FR, fc_size), F(FB, 10)
    COLW, GAP = 242, 9
    TOP, BOTTOM = hy + 124, 986

    def story_lines(headline, context):
        return wrap(d, headline, fh, COLW), wrap(d, context, fc, COLW)

    def story_h(headline, context, source):
        hl, cl = story_lines(headline, context)
        h = len(hl) * fh_lh + len(cl) * fc_lh + 3
        lastw = d.textlength(cl[-1], font=fc) if cl else 0
        if lastw + 10 + d.textlength(source.upper(), font=fs) > COLW:
            h += 12
        return h

    items = []
    for region in REGIONS:
        items.append(("header", region))
        for st in region[2]:
            items.append(("story", region, st))

    def item_h(it):
        if it[0] == "header":
            return 22
        return story_h(*it[2])

    heights = [item_h(it) for it in items]
    budget = BOTTOM - TOP

    def chunk_h(a, b):
        h = sum(heights[a:b])
        if a > 0 and items[a][0] == "story":
            h += 22  # (CONT.) band at the top of the chunk
        return h

    # Choose 3 break points -> 4 contiguous, balanced chunks (reading order kept).
    n = len(items)
    best = None
    for i in range(1, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                mx = max(chunk_h(0, i), chunk_h(i, j), chunk_h(j, k), chunk_h(k, n))
                if best is None or mx < best[0]:
                    best = (mx, i, j, k)
    if best is None or best[0] > budget:
        return None, (best[0] - budget) if best else 9999
    _, bi, bj, bk = best
    chunks = [(0, bi), (bi, bj), (bj, bk), (bk, n)]

    for ci, (a, b) in enumerate(chunks):
        x = M + ci * (COLW + GAP)
        y = TOP
        cur_region = None
        for idx in range(a, b):
            it = items[idx]
            if idx == a and it[0] == "story":
                name, colour, _ = it[1]
                d.rectangle([x, y, x + COLW, y + 20], fill=colour)
                d.text((x + 7, y + 3), name + " (CONT.)", font=F(FB, 12), fill=(255, 255, 255))
                y += 22
                cur_region = it[1]
            if it[0] == "header":
                region = it[1]
                cur_region = region
                name, colour, stories = region
                d.rectangle([x, y, x + COLW, y + 20], fill=colour)
                d.text((x + 7, y + 3), name, font=F(FB, 12), fill=(255, 255, 255))
                cnt = str(len(stories))
                d.text((x + COLW - 7 - d.textlength(cnt, font=F(FB, 12)), y + 3), cnt, font=F(FB, 12), fill=(255, 255, 255))
                y += 22
            else:
                headline, context, source = it[2]
                hl, cl = story_lines(headline, context)
                for ln in hl:
                    d.text((x, y), ln, font=fh, fill=INK)
                    y += fh_lh
                for ln in cl:
                    d.text((x, y), ln, font=fc, fill=(52, 50, 46))
                    y += fc_lh
                lastw = d.textlength(cl[-1], font=fc) if cl else 0
                stag = source.upper()
                if lastw + 10 + d.textlength(stag, font=fs) <= COLW:
                    d.text((x + lastw + 10, y - fc_lh + 1), stag, font=fs, fill=GRAY)
                else:
                    d.text((x, y), stag, font=fs, fill=GRAY)
                    y += 12
                y += 3

    # ---------- footer ----------
    d.line([M, 988, W - M, 988], fill=RULE, width=1)
    fy = 993
    for ln in wrap(d, SOURCES_LINE, F(FR, 9), W - 2 * M):
        d.text((M, fy), ln, font=F(FR, 9), fill=GRAY)
        fy += 11
    return img, 0


def render_fit():
    ladder = [(14, 17, 12, 15), (13, 16, 12, 14), (13, 16, 11, 14), (13, 15, 11, 13)]
    for fh_size, fh_lh, fc_size, fc_lh in ladder:
        img, over = render(fh_size, fh_lh, fc_size, fc_lh)
        if img is not None:
            print(f"fit: headline {fh_size}/{fh_lh}, context {fc_size}/{fc_lh}")
            return img
    raise SystemExit("digest does not fit at any ladder step")


def main():
    img = render_fit()
    img.save(OUT)
    with open(OUT, "rb") as fh:
        data = fh.read()
    img2 = render_fit()
    buf = io.BytesIO()
    img2.save(buf, format="PNG")
    assert buf.getvalue() == data, "render is not deterministic"
    print("entry.png", len(data), "bytes", img.size, "sha256", hashlib.sha256(data).hexdigest())
    print("deterministic: OK")


if __name__ == "__main__":
    main()
