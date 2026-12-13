"""Check WCAG contrast of every color pair that actually touches in tokens.css,
in light and dark mode, for typical color vision and simulated color vision deficiencies.
Run: python3 guidelines/check-contrast.py"""
import math, re, sys, pathlib

css = (pathlib.Path(__file__).parent / "tokens.css").read_text()
roles = {m[0]: (m[1:4], m[4:7]) for m in re.findall(
    r"--color-([\w-]+): light-dark\(oklch\(([\d.]+)% ([\d.]+) ([\d.]+)\), oklch\(([\d.]+)% ([\d.]+) ([\d.]+)\)\)", css)}

# (foreground, background, minimum ratio, where the pair appears). Keep in sync with guidelines/README.md §8.
PAIRS = [
    ("fg", "bg", 7, "body text"),
    ("fg-muted", "bg", 4.5, "secondary text, captions"),
    ("accent", "bg", 4.5, "links"),
    ("danger", "bg", 4.5, "error text"),
    ("caution", "bg", 4.5, "caution text"),
    ("success", "bg", 4.5, "success text"),
    ("bg", "fg", 7, "button label"),
    ("bg", "accent", 4.5, "button label on hover"),
    ("border", "bg", 3, "input borders, rules"),
    ("focus", "bg", 3, "focus ring"),
    ("fg", "surface", 7, "body text on a card"),
    ("fg-muted", "surface", 4.5, "secondary text on a card or a surface section"),
]

# Machado, Oliveira & Fernandes (2009), severity 1.0, applied to linear sRGB.
CVD = {
    "typical": None,
    "protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
    "tritan": ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900)),
}

def linear_rgb(l, c, h):
    l, c, h = float(l) / 100, float(c), math.radians(float(h))
    a, b = c * math.cos(h), c * math.sin(h)
    l_, m_, s_ = (l + 0.3963377774 * a + 0.2158037573 * b) ** 3, (l - 0.1055613458 * a - 0.0638541728 * b) ** 3, (l - 0.0894841775 * a - 1.2914855480 * b) ** 3
    rgb = (4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
           -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
           -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_)
    return tuple(min(max(x, 0), 1) for x in rgb)  # clipped to the sRGB gamut

def luminance(color, cvd=None):
    rgb = linear_rgb(*color)
    if cvd:
        rgb = tuple(min(max(sum(m * x for m, x in zip(row, rgb)), 0), 1) for row in cvd)
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]

def ratio(a, b, cvd=None):
    hi, lo = sorted((luminance(a, cvd), luminance(b, cvd)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

# Sanity checks: white on black is 21:1; greys are unchanged by every simulation.
assert abs(ratio(("100", "0", "0"), ("0", "0", "0")) - 21) < 0.01
assert all(abs(ratio(("60", "0", "0"), ("0", "0", "0"), m) - ratio(("60", "0", "0"), ("0", "0", "0"))) < 0.05 for m in CVD.values())

missing = {r for p in PAIRS for r in p[:2]} - set(roles)
assert not missing, f"missing roles: {missing}"

failed = False
print(f"{'mode':5} {'pair':22} {'min':>4}  " + "  ".join(f"{k:>7}" for k in CVD))
for mode, name in ((0, "light"), (1, "dark")):
    for fg, bg, need, where in PAIRS:
        values = [ratio(roles[fg][mode], roles[bg][mode], m) for m in CVD.values()]
        ok = min(values) >= need
        failed |= not ok
        print(f"{name:5} {fg + ' on ' + bg:22} {need:>4}  " + "  ".join(f"{v:7.2f}" for v in values) + ("" if ok else "  FAIL") + f"  ({where})")
    # Links are told apart from body text by an underline, not by color, so this pair is reported, not required.
    v = min(ratio(roles["accent"][mode], roles["fg"][mode], m) for m in CVD.values())
    print(f"{name:5} accent vs fg (info)     -   lowest {v:.2f}  links must keep their underline")
    # Status colors share lightness and chroma, so they are told apart by symbol and words, not by color.
    status = [roles[r][mode] for r in ("danger", "caution", "success", "focus")]
    assert len({(l, c) for l, c, _ in status}) == 1, f"{name}: status colors must share lightness and chroma"
# Color grounds (.tone-deep, .tone-pale) take any hue: check their roles at every 15 degrees.
def tone_roles(name):
    block = re.search(r"\.view > \.%s \{(.*?)\}" % name, css, re.S)[1]
    out = {}
    for role, value in re.findall(r"--color-([\w-]+): (.+?);", block):
        parts = re.findall(r"oklch\(([\d.]+)% ([\d.]+) ([\d.]+|var\(--hue\))\)", value)
        out[role] = (parts[0], parts[-1])  # (light, dark); a plain oklch() is the same in both
    return out
TONE_PAIRS = [("fg", "bg", 7), ("fg-muted", "bg", 4.5), ("border", "bg", 3)]
for name in ("tone-deep", "tone-pale"):
    t = tone_roles(name)
    for mode, mname in ((0, "light"), (1, "dark")):
        for fg, bg, need in TONE_PAIRS:
            lows = []
            for hue in range(0, 360, 15):
                at = lambda c: tuple(str(hue) if x == "var(--hue)" else x for x in c)
                lows.append((min(ratio(at(t[fg][mode]), at(t[bg][mode]), m) for m in CVD.values()), hue))
            low, hue = min(lows)
            ok = low >= need
            failed |= not ok
            print(f"{mname:5} {name + ' ' + fg:22} {need:>4}  lowest {low:.2f} at hue {hue}" + ("" if ok else "  FAIL"))
sys.exit(failed)
