#!/usr/bin/env python3
"""Draw 'The World in One Image - Sunday 29 November 2026'.

Election-night newspaper front page: cream paper, black serif ink, one red
accent, a parliament seat bar for Spain's snap election as the lead visual.
Deterministic: pure PIL drawing, no randomness, no timestamps.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 229)
INK = (18, 18, 18)
RED = (178, 32, 42)
GREY = (110, 104, 94)
PP_BLUE = (43, 92, 158)
PSOE_RED = (208, 52, 44)
VOX_GREEN = (88, 152, 44)
OTH_GREY = (150, 144, 132)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, width, lh, fill=INK):
    for ln in wrap(d, text, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def header(d, x, y, text, width):
    d.text((x, y), text, font=F(SANS_B, 21), fill=RED)
    d.line([(x, y + 30), (x + width, y + 30)], fill=INK, width=2)
    return y + 40


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 40                      # margin
IW = W - 2 * M              # inner width

# ---------- masthead ----------
d.line([(M, 26), (W - M, 26)], fill=INK, width=3)
t = "THE WORLD IN ONE IMAGE"
f = F(SANS_B, 27)
d.text(((W - d.textlength(t, font=f)) / 2, 38), t, font=f, fill=INK)
t = "SUNDAY 29 NOVEMBER 2026"
f = F(SERIF_B, 47)
d.text(((W - d.textlength(t, font=f)) / 2, 74), t, font=f, fill=INK)
d.line([(M, 134), (W - M, 134)], fill=INK, width=1)
d.line([(M, 139), (W - M, 139)], fill=INK, width=3)

# ---------- lead: Spain ----------
d.text((M, 156), "SPAIN \u00b7 SNAP ELECTION \u00b7 ELECTION NIGHT",
       font=F(SANS_B, 23), fill=RED)
t = "SPAIN TURNS RIGHT"
size = 86
while d.textlength(t, font=F(SERIF_B, size)) > IW and size > 40:
    size -= 2
f = F(SERIF_B, size)
d.text(((W - d.textlength(t, font=f)) / 2, 188), t, font=f, fill=INK)
y = para(d, M, 292,
         "Feij\u00f3o\u2019s People\u2019s Party wins the snap election; "
         "Vox surges into the kingmaker\u2019s seat as S\u00e1nchez concedes "
         "after eight years in power.",
         F(SERIF_I, 27), IW, 36)

# ---------- seat bar ----------
parties = [("PP", 134, PP_BLUE), ("PSOE", 117, PSOE_RED),
           ("VOX", 51, VOX_GREEN), ("OTHERS", 48, OTH_GREY)]
bar_y, bar_h, total = 386, 52, 350
x = M
for name, seats, col in parties:
    w = IW * seats / total
    d.rectangle([x, bar_y, x + w, bar_y + bar_h], fill=col)
    lab = f"{name} {seats}" if name != "OTHERS" else f"OTH {seats}"
    lf = F(SANS_B, 20)
    d.text((x + (w - d.textlength(lab, font=lf)) / 2, bar_y + 14),
           lab, font=lf, fill=(255, 255, 255))
    x += w
maj_x = M + IW * 176 / total
d.line([(maj_x, bar_y - 10), (maj_x, bar_y + bar_h + 6)], fill=INK, width=3)
d.text((maj_x + 8, bar_y - 34), "MAJORITY 176", font=F(SANS_B, 19), fill=INK)
y = para(d, M, bar_y + bar_h + 14,
         "PP + VOX = 185 \u2014 a right bloc past the line \u00b7 Turnout 78%, "
         "highest since 1982 \u00b7 If Vox joins the government, the far right "
         "enters national office for the first time since the Franco era.",
         F(SERIF, 20), IW, 25)
d.line([(M, y + 10), (W - M, y + 10)], fill=INK, width=2)

# ---------- three columns ----------
COLW, GAP = 296, 28
c1, c2, c3 = M, M + COLW + GAP, M + 2 * (COLW + GAP)
TOP = y + 26
body = F(SERIF, 19)

y1 = header(d, c1, TOP, "OPEC+ \u2014 NO 2027 DEAL", COLW)
y1 = para(d, c1, y1,
          "Ministers end Sunday\u2019s meeting with no 2027 quotas; the "
          "decision is put off to 6 June 2027. Brent closed Friday at $95.44.",
          body, COLW, 24)
y1 = header(d, c1, y1 + 12, "MARKETS \u2014 BEST WEEK", COLW)
y1 = para(d, c1, y1,
          "Wall Street\u2019s best week since April 2025: Dow +5.5%, "
          "S&P 500 +5.6%, Nasdaq +6.7%. Friday closes: S&P 7,297.49 \u00b7 "
          "Nasdaq 24,129.50 \u00b7 Dow \u224850,775. US markets closed Sunday.",
          body, COLW, 24)

y2 = header(d, c2, TOP, "GULF \u2014 MISSILE DOWNED", COLW)
y2 = para(d, c2, y2,
          "The Saudi-led coalition says it destroyed a Houthi ballistic "
          "missile fired at the kingdom\u2019s south. Pakistan deploys troops "
          "to Saudi Arabia.",
          body, COLW, 24)
y2 = header(d, c2, y2 + 12, "UKRAINE \u2014 REFINERIES HIT", COLW)
y2 = para(d, c2, y2,
          "Ukrainian drones strike the Novoshakhtinsk and Samara oil "
          "refineries inside Russia. Moscow CLAIMS 1,000+ drones shot down "
          "overnight \u2014 a claim, not verified. A Russian strike on "
          "Zaporizhzhia kills 1.",
          body, COLW, 24)

y3 = header(d, c3, TOP, "KAMCHATKA QUAKE 6.7", COLW)
y3 = para(d, c3, y3,
          "A magnitude 6.7 earthquake strikes near Yelizovo, on Russia\u2019s "
          "Kamchatka Peninsula.",
          body, COLW, 24)
y3 = header(d, c3, y3 + 12, "ALSO TODAY", COLW)
y3 = para(d, c3, y3,
          "Iran standoff: Tehran\u2019s claim, Trump\u2019s denial "
          "\u00b7 Hackers breach the US Air Force\u2019s Cloud One platform; "
          "Pentagon: systems secure \u00b7 UK cyberattack on pension "
          "systems \u00b7 OpenAI countersues Apple \u00b7 Duterte faces the "
          "ICC \u00b7 Swiss back looser arms exports \u00b7 School blast in "
          "Afghanistan kills 7\u201310, injures about 100.",
          F(SERIF, 17), COLW, 22)
print("columns end:", y1, y2, y3)

# ---------- footer ----------
d.line([(M, 972), (W - M, 972)], fill=INK, width=2)
t = ("Sunday 29 November 2026 \u00b7 Figures as reported on the day \u00b7 "
     "Claims are labelled as claims")
f = F(SANS, 17)
d.text(((W - d.textlength(t, font=f)) / 2, 984), t, font=f, fill=GREY)

img.save("/home/hatch/workspace/makefun/newsimage8/repo/entry.png")
print("written")
