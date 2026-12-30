#!/usr/bin/env python3
"""Deterministic original vector illustration for Still Thinking.

This is a fictional molecular-inspired ribbon study, not structural or experimental data.
Run from any folder; output is kept beside this script as an alternate study.
"""
import math
import random
from pathlib import Path

W, H = 960, 700
random.seed(81)
parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Form / Information</title><desc id="desc">An original generative study of biomolecular-inspired ribbons, fine filaments and a point field, not a real protein structure or scientific dataset.</desc>
<defs>
 <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse" x="40" y="42"><path d="M48 0H0V48" fill="none" stroke="#9FA6AF" stroke-opacity=".17" stroke-width=".8"/></pattern>
 <linearGradient id="veil" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#D8E2F3" stop-opacity=".68"/><stop offset="1" stop-color="#D8E2F3" stop-opacity="0"/></linearGradient>
 <linearGradient id="ribbon" x1="0" y1="0" x2="1" y2=".8"><stop stop-color="#A7BCDF" stop-opacity=".15"/><stop offset=".25" stop-color="#3659AD" stop-opacity=".3"/><stop offset=".52" stop-color="#D8E2F3" stop-opacity=".18"/><stop offset=".77" stop-color="#3659AD" stop-opacity=".24"/><stop offset="1" stop-color="#D8E2F3" stop-opacity=".1"/></linearGradient>
 <clipPath id="frame"><rect x="40" y="28" width="888" height="636"/></clipPath>
</defs>
<rect x="40" y="28" width="888" height="636" fill="url(#grid)"/>
<g fill="none" stroke="#9FA6AF" stroke-width=".8" opacity=".65"><path d="M40 28V664H928"/><path d="M34 76H46 M34 124H46 M34 172H46 M34 220H46 M34 268H46 M34 316H46 M34 364H46 M34 412H46 M34 460H46 M34 508H46 M34 556H46 M34 604H46 M88 658V670 M184 658V670 M280 658V670 M376 658V670 M472 658V670 M568 658V670 M664 658V670 M760 658V670 M856 658V670"/></g>
<g clip-path="url(#frame)">''']

def points_str(points):
    return ' '.join(f'{x:.2f},{y:.2f}' for x,y in points)

def spline(ctrl, detail=18):
    out=[]
    pts=[ctrl[0],*ctrl,ctrl[-1]]
    for i in range(1,len(pts)-2):
        p0,p1,p2,p3=pts[i-1:i+3]
        for j in range(detail):
            t=j/detail;t2=t*t;t3=t2*t
            out.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t2+(-a+3*b-3*c+d)*t3) for a,b,c,d in zip(p0,p1,p2,p3)))
    out.append(ctrl[-1]);return out

def contour(cx,cy,rx,ry,seed):
    rnd=random.Random(seed); a1,a2,a3=(rnd.random()*6.28 for _ in range(3)); res=[]
    for j in range(220):
        t=2*math.pi*j/220;r=1+.14*math.sin(5*t+a1)+.07*math.sin(10*t+a2)+.035*math.sin(19*t+a3)
        res.append((cx+rx*r*math.cos(t),cy+ry*r*math.sin(t)))
    return res

# Transparent density-inspired organic contours in the distance.
for cx,cy,rx,ry,seed in [(547,248,140,172,10),(644,392,155,128,11),(389,437,149,132,13)]:
    p=contour(cx,cy,rx,ry,seed)
    parts.append(f'<polygon points="{points_str(p)}" fill="url(#veil)" stroke="#9EB5DC" stroke-width="1.05" stroke-opacity=".45"/>')
    for f in [.74,.52,.33]:
        q=[(cx+(x-cx)*f,cy+(y-cy)*f) for x,y in p]
        parts.append(f'<polygon points="{points_str(q)}" fill="none" stroke="#A0B5D7" stroke-width=".7" stroke-opacity=".26"/>')

# Precisely spaced dots (deliberately abstract, not data) form two distributed fields.
for cx,cy,rx,ry,count,angle in [(180,460,147,92,172,-.68),(803,235,134,107,220,-.57)]:
    ca,sa=math.cos(angle),math.sin(angle)
    for j in range(count):
        th=j*2.399963229728653;r=math.sqrt((j+.55)/count); a=rx*r*math.cos(th); b=ry*r*math.sin(th)
        x=cx+a*ca-b*sa+random.uniform(-2,2);y=cy+a*sa+b*ca+random.uniform(-2,2)
        opacity=.24+.53*(1-r)+random.random()*.12
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.6,1.65):.2f}" fill="#3659AD" opacity="{opacity:.2f}"/>')

# Delicate orbital traces unify the otherwise asymmetric composition.
parts.append('<g fill="none" stroke="#3659AD" stroke-width="1" opacity=".50"><path d="M125 353C123 184 273 83 479 109S809 225 822 391"/><path d="M305 532C445 603 825 594 874 458S704 294 497 333" stroke-dasharray="3 4"/><path d="M189 551C353 665 750 634 860 507"/></g>')
for x,y in [(125,353),(330,119),(822,391),(874,458),(628,607),(189,551)]:
    parts.append(f'<circle cx="{x}" cy="{y}" r="3.3" fill="#3659AD"/>')

# A twisted, variable-width ribbon is drawn as a filled surface and individually
# modulated filaments. Each piece follows a Catmull–Rom centreline.
def ribbon(ctrl, phase, width=44,n=33,opacity=.87,ink='#3659AD'):
    p=spline(ctrl); framed=[]
    for i,(x,y) in enumerate(p):
        a=p[max(i-1,0)];b=p[min(i+1,len(p)-1)];dx=b[0]-a[0];dy=b[1]-a[1];mag=math.hypot(dx,dy) or 1
        t=i/(len(p)-1)
        taper=math.sin(math.pi*t)**.34
        twist=math.cos(2*math.pi*(2.3*t+.17*math.sin(6*t))+phase)
        w=(width*(.32+.68*abs(twist))*(.6+.4*math.sin(9*t+phase)**2))*taper
        framed.append((x,y,-dy/mag,dx/mag,w,twist,t))
    def strand(u):
        pts=[]
        for x,y,nx,ny,w,twist,t in framed:
            v=u*w*(.82+.18*math.cos(8*t+u))
            bow=(1-u*u)*w*.20*twist
            pts.append((x+nx*(v+bow),y+ny*(v+bow)))
        return pts
    perimeter=strand(-1)+list(reversed(strand(1)))
    parts.append(f'<polygon points="{points_str(perimeter)}" fill="url(#ribbon)" stroke="{ink}" stroke-width=".95" stroke-opacity=".62"/>')
    for k in range(n):
        u=2*k/(n-1)-1; pts=strand(u)
        shade=ink if k%6 else '#23395D'
        a=opacity*(.35+.43*(1-abs(u))+.14*math.cos(k*.49)**2)
        parts.append(f'<polyline points="{points_str(pts)}" fill="none" stroke="{shade}" stroke-width="{.61 if k%6 else .9}" stroke-opacity="{a:.3f}" stroke-linecap="round" stroke-linejoin="round"/>')

ribbon([(359,173),(431,100),(495,150),(462,225),(506,305),(639,325),(680,407),(598,472),(482,421),(428,370),(316,418),(245,491)],1.1,40,26,.62,'#617BAE')
ribbon([(248,457),(160,399),(213,311),(317,333),(377,254),(340,200),(371,158),(455,185),(501,242),(555,213),(605,151),(665,186),(707,270),(785,274),(834,332),(783,400),(685,366),(645,447),(538,504),(441,472),(378,535),(313,551),(280,495)],.4,67,43,.95)
ribbon([(522,181),(584,236),(531,282),(485,351),(556,399),(667,394),(704,487),(618,556),(522,519),(432,568),(365,525),(405,444),(483,412)],2.1,37,28,.82,'#334B79')
ribbon([(300,294),(379,343),(451,285),(511,337),(590,340),(670,292),(724,330),(716,385)],1.7,26,21,.74,'#4970C0')
parts.append('</g></svg>')
out=Path(__file__).resolve().with_name('form-information-study.svg')
out.write_text('\n'.join(parts)+'\n',encoding='utf-8')
print(out)
