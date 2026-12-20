"""Render the dark terminal profile from the bundled portrait point data."""
import json,html
from pathlib import Path
out=Path(__file__).resolve().parent
s=[]
def add(v):s.append(v)
def rect(x,y,w,h,f,stroke='none',r=0):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{stroke}"/>')
def line(x,y,x2,y2,c='#314238',dash=None):
    add(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def t(x,y,txt,size=15,fill='#D6DFD8',weight='400',anchor='start',spacing=0):
    add(f'<text x="{x}" y="{y}" font-family="ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}">{html.escape(txt)}</text>')
green='#A1CDAA'; muted='#829487'; dark='#111814'
def section(y,title):
    t(367,y,title,15,green,'600')
    line(367+len(title)*9.1+18,y-5,928,y-5,'#34443B','3 5')
def info(y,k,v):
    t(367,y,k,15,green)
    end=367+len(k)*9+12
    start=928-len(v)*9.05-12
    if start>end:line(end,y-4,start,y-4,'#46564B','2 5')
    t(928,y,v,15,'#D6DFD8',anchor='end')
def chips(y,labels):
    x=475
    for label in labels:
        w=len(label)*8.25+18
        rect(x,y-17,w,23,'#1B2921','#34493B',11)
        t(x+w/2,y-1,label,13,'#C1D2C3',anchor='middle')
        x+=w+6
add('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="586" viewBox="0 0 960 586" role="img" aria-labelledby="title desc">')
add('<title id="title">Afeez Sule — Developer profile</title><desc id="desc">A dark green terminal-style profile featuring a stippled illustration derived from the GitHub avatar, software engineering and data science leadership, Proad, technical stack, and selected project achievements.</desc>')
rect(0,0,960,586,'#101612',r=13)
rect(0.5,0.5,959,585,'none','#334039',13)
# header
for i,c in enumerate(['#6B826D','#58705C','#435749']):
    add(f'<circle cx="{22+i*16}" cy="24" r="4" fill="{c}"/>')
t(480,28,'cyberpunk738 / profile',13,muted,anchor='middle',spacing=1)
t(928,28,'github.com',13,muted,anchor='end')
line(0,47,960,47)
# left visual map
t(23,71,'VISUAL MAP',11,muted,spacing=2)
rect(22,83,319,413,'#121B16','#2C3C32',3)
# grid
for x in range(38,341,24):line(x,84,x,495,'#19271F')
for y in range(99,496,24):line(23,y,340,y,'#19271F')
# stipple avatar. Slightly lifted midtones so facial features are visible.
# display at 296x296, with isolated head+shoulders, and green halftone dots.
for cx,cy,radius,opacity in json.loads((out/'dots.json').read_text()):
    add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{radius:.2f}" fill="{green}" opacity="{opacity:.2f}"/>')
# crosshair corners
for x,y,sx,sy in [(22,83,1,1),(341,83,-1,1),(22,496,1,-1),(341,496,-1,-1)]:
    add(f'<path d="M{x+sx*14} {y} H{x} V{y+sy*14}" stroke="{green}" stroke-width="1.5" fill="none"/>')
line(36,458,326,458,'#33443A','2 5')
t(37,476,'SOURCE: GITHUB AVATAR',10,muted,spacing=.6)
t(326,476,'ID / 738',10,muted,anchor='end')
# main
t(367,79,'afeez@github:~$',17,green,'600')
t(367,121,'Afeez Sule',35,'#E1EBE2','700')
t(367,148,'Software engineer · Data science lead (GDG)',16,'#B0C1B3')
info(179,'Building','Proad / Agentic PCB design')
info(203,'Focus','AI · Web · Developer tools')
info(227,'Recognition','Build54 hackathon winner')
section(262,'Stack')
for y,label,ls in [(289,'Languages',['TypeScript','JavaScript','Python']),(318,'Frontend',['React','Next.js','Tailwind CSS']),(347,'Backend',['Node.js','PostgreSQL']),(376,'Graphics',['Three.js','WebGL','Canvas']),(405,'Systems',['Playwright','WebRTC','WebSockets'])]:
    t(367,y,label,14,green)
    chips(y,ls)
section(439,'Selected builds')
info(466,'Proad','AI-powered PCB design and repair')
info(489,'Vanguard','Financial intelligence')
info(512,'FUOYE Explore','Interactive 3D campus map')
# footer with evidence, unambiguous metrics
line(22,529,928,529)
t(23,553,'FUOYE EXPLORE',11,muted,spacing=1)
t(23,572,'University-recognized open-source project',13,'#C2D1C4')
t(575,557,'10K+',23,green,'700')
t(575,575,'Visits',11,muted)
t(732,557,'60K+',23,green,'700')
t(732,575,'LinkedIn impressions',11,muted)
add('</svg>')
(out/'dark.svg').write_text('\n'.join(s))
