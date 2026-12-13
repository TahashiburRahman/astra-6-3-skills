"""Seeded SVG circle placement with a protected rectangle and bounded search."""
import argparse
import random
import sys

PALETTE=("#345995","#F0B429","#45A69B","#DA6C5A")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key,default in (("seed",1),("width",400),("height",300),("count",20),("gap",6),("margin",8)):
        p.add_argument("--"+key,type=int,default=default)
    p.add_argument("--reserve",type=int,nargs=4)
    a=p.parse_args()
    if not (32<=a.width<=4096 and 32<=a.height<=4096 and 1<=a.count<=120
            and 0<=a.gap<=128 and 0<=a.margin<=128):
        p.error("canvas, count, gap, or margin out of limits")
    box=None
    if a.reserve:
        x,y,w,h=a.reserve
        if x<0 or y<0 or w<1 or h<1 or x+w>a.width or y+h>a.height:
            p.error("invalid protected rectangle")
        box=x,y,x+w,y+h
    rng=random.Random(a.seed)
    placed=[]
    for _ in range(5000):
        if len(placed)==a.count:
            break
        r=rng.randrange(6,17)
        inset=a.margin+r
        if min(a.width,a.height)<2*inset:
            continue
        x,y=rng.randint(inset,a.width-inset),rng.randint(inset,a.height-inset)
        if box:
            nx=max(box[0],min(x,box[2])); ny=max(box[1],min(y,box[3]))
            if (x-nx)**2+(y-ny)**2 < (r+a.gap)**2:
                continue
        if any((x-cx)**2+(y-cy)**2 < (r+cr+a.gap)**2 for cx,cy,cr,_ in placed):
            continue
        placed.append((x,y,r,rng.choice(PALETTE)))
    print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {a.width} {a.height}">')
    print('<rect width="100%" height="100%" fill="#F7F2E8"/>')
    for x,y,r,color in placed:
        print(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
    print("</svg>")
    if len(placed)!=a.count:
        print(f"Underfilled: placed {len(placed)} of {a.count}",file=sys.stderr)
        return 1
    return 0


if __name__=="__main__":
    raise SystemExit(main())
