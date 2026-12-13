"""Compute contrast for two opaque sRGB hex colors without external calls."""
import argparse
import json
import math
import re


def luminance(text):
    if not re.fullmatch(r"#?[a-fA-F0-9]{6}",text):
        raise ValueError("expected six-digit opaque sRGB hex")
    s=text.lstrip("#")
    parts=[int(s[i:i+2],16)/255 for i in (0,2,4)]
    lin=[c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in parts]
    return sum(x*w for x,w in zip(lin,(0.2126,0.7152,0.0722)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("foreground")
    p.add_argument("background")
    p.add_argument("--minimum",type=float)
    a=p.parse_args()
    try:
        lo,hi=sorted((luminance(a.foreground),luminance(a.background)))
        if a.minimum is not None and (not math.isfinite(a.minimum) or not 1<=a.minimum<=21):
            raise ValueError("minimum must be finite and between 1 and 21")
    except ValueError as err:
        p.exit(2,f"Error: {err}\n")
    ratio=(hi+0.05)/(lo+0.05)
    passes=None if a.minimum is None else ratio>=a.minimum
    print(json.dumps({"ratio":ratio,"minimum":a.minimum,"passes":passes}))
    return int(passes is False)


if __name__=="__main__":
    raise SystemExit(main())
