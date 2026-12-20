"""Create an independently designed GitHub contribution map with a snake-style scan.

Default: use bundled public contribution-level snapshot. --refresh fetches
the public contribution calendar, then recreates the SVG. No credentials required.
"""
from pathlib import Path
from html.parser import HTMLParser
from datetime import date, timedelta
from urllib.request import Request, urlopen
import argparse, json, re
BASE=Path(__file__).resolve().parent
class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days={}
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='td' and 'data-date' in a and 'data-level' in a:
            try:
                d=date.fromisoformat(a['data-date'])
                n=int(a['data-level'])
                if 0<=n<=4: self.days[str(d)]=n
            except ValueError: pass
def parse_calendar(raw):
    p=Calendar()
    p.feed(raw)
    if len(p.days)<300: raise ValueError('Contribution calendar incomplete; keeping previous snapshot.')
    return dict(sorted(p.days.items()))
def render(days):
    d0=date.fromisoformat(min(days))
    sunday=d0-timedelta(days=(d0.weekday()+1)%7)
    d1=date.fromisoformat(max(days))
    weeks=(d1-sunday).days//7+1
    colors=['#202D25','#314B37','#436A4D','#65996B','#A1CDAA']
    x0=70;y0=55;dx=15.5;dy=15.5;cell=11.5
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="205" viewBox="0 0 960 205" role="img" aria-labelledby="title desc">','<title id="title">GitHub contribution calendar</title><desc id="desc">Public contribution intensity by day, with a decorative animated scan marker.</desc>','<rect x=".5" y=".5" width="959" height="204" rx="12" fill="#101612" stroke="#334039"/>']
    def tx(x,y,s,sz=12,c='#829487',extra=''):
        svg.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-family="Consolas, Liberation Mono, monospace" fill="{c}" {extra}>{s}</text>')
    tx(22,25,'afeez@github:~$ contribution-log',14,'#A1CDAA')
    tx(938,25,f'{d0:%b %Y} – {d1:%b %Y}',12,extra='text-anchor="end"')
    for row,label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]:tx(22,y0+row*dy+10,label,11)
    previous=None
    for w in range(weeks):
        month=(sunday+timedelta(days=w*7+3)).strftime('%b')
        if month!=previous:
            tx(x0+w*dx,47,month,10);previous=month
    for day,level in days.items():
        dt=date.fromisoformat(day)
        off=(dt-sunday).days;w,r=divmod(off,7)
        svg.append(f'<rect x="{x0+w*dx:.1f}" y="{y0+r*dy:.1f}" width="{cell}" height="{cell}" rx="2" fill="{colors[level]}"><title>{dt}: contribution activity level {level} of 4</title></rect>')
    # Scan the actual grid without altering its contribution values.
    left=x0+cell/2; right=x0+(weeks-1)*dx+cell/2
    route='M '+f'{left} {y0+cell/2}'
    for r in range(7):
        y=y0+r*dy+cell/2; end=right if r%2==0 else left
        if r:route+=f' V {y}'
        route+=f' H {end}'
    # Offset the head and tail along the same path to create a snake-style trail.
    for i in range(5, -1, -1):
        radius=4.4-i*.45
        opacity=1-i*.12
        svg.append(f'<circle r="{radius:.2f}" fill="#e2f6d7" opacity="{opacity:.2f}"><animateMotion dur="36s" begin="{i*.09:.2f}s" repeatCount="indefinite" path="{route}"/></circle>')
    tx(22,186,'Public GitHub activity · intensity, not exact counts',11)
    tx(760,186,'Less',11)
    for i,c in enumerate(colors):svg.append(f'<rect x="{801+i*15}" y="176" width="11" height="11" rx="2" fill="{c}"/>')
    tx(882,186,'More',11)
    svg.append('</svg>')
    return '\n'.join(svg)+'\n'
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--refresh',action='store_true')
    p.add_argument('--html',type=Path,help=argparse.SUPPRESS)
    args=p.parse_args()
    snapshot=BASE/'contributions.json'
    if args.refresh or args.html:
        raw=args.html.read_text() if args.html else urlopen(Request('https://github.com/users/Cyberpunk738/contributions',headers={'User-Agent':'Cyberpunk738-profile-calendar/1.0'}),timeout=20).read().decode()
        days=parse_calendar(raw)
        snapshot.write_text(json.dumps(days,indent=2)+'\n')
    else: days=json.loads(snapshot.read_text())
    (BASE/'snake.svg').write_text(render(days))
    print(f'Rendered {len(days)} contribution days')
