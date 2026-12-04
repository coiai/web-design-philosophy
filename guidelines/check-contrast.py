"""Check WCAG contrast of the color roles in tokens.css, in light and dark mode.
Run: python3 guidelines/check-contrast.py"""
import math, re, sys, pathlib

css = (pathlib.Path(__file__).parent / "tokens.css").read_text()
roles = {m[0]: (m[1:4], m[4:7]) for m in re.findall(
    r"--color-([\w-]+): light-dark\(oklch\(([\d.]+)% ([\d.]+) ([\d.]+)\), oklch\(([\d.]+)% ([\d.]+) ([\d.]+)\)\)", css)}

def luminance(l, c, h):
    l, c, h = float(l) / 100, float(c), math.radians(float(h))
    a, b = c * math.cos(h), c * math.sin(h)
    l_, m_, s_ = (l + 0.3963377774 * a + 0.2158037573 * b) ** 3, (l - 0.1055613458 * a - 0.0638541728 * b) ** 3, (l - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
    g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
    bl = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_
    r, g, bl = (min(max(x, 0), 1) for x in (r, g, bl))  # linear sRGB, clipped to gamut
    return 0.2126 * r + 0.7152 * g + 0.0722 * bl

def ratio(a, b):
    hi, lo = sorted((luminance(*a), luminance(*b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

# role on bg -> required ratio (WCAG: 7 = AAA text, 4.5 = AA text, 3 = UI components)
required = {"fg": 7, "fg-muted": 4.5, "accent": 4.5, "danger": 4.5, "border": 3, "focus": 3}
assert set(required) <= set(roles), f"missing roles: {set(required) - set(roles)}"
failed = False
for mode in (0, 1):
    for role, need in required.items():
        r = ratio(roles[role][mode], roles["bg"][mode])
        ok = r >= need
        failed |= not ok
        print(f"{'light' if mode == 0 else 'dark ':5} {role:9} {r:5.2f} (>= {need}) {'ok' if ok else 'FAIL'}")
# black/white sanity check of the conversion
assert abs(ratio(("100", "0", "0"), ("0", "0", "0")) - 21) < 0.01
sys.exit(failed)
