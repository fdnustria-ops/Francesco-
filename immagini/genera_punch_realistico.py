import math, random
random.seed(7)
W,H=800,1000
out=[]
def add(s): out.append(s)
def clamp(v,a=0,b=255): return max(a,min(b,int(v)))
def col(rgb,f=1.0,j=0):
    return "#%02x%02x%02x"%tuple(clamp(c*f+random.uniform(-j,j)) for c in rgb)

def fur_ellipse(cx,cy,rx,ry,n,base,length,down=0.5,width=(1.2,2.6),op=(0.55,0.95),curl=0.35,light=(-0.6,-0.8),contrast=0.45,jit=12):
    pts=[]
    for _ in range(n):
        while True:
            u,v=random.uniform(-1,1),random.uniform(-1,1)
            if u*u+v*v<=1: break
        pts.append((u,v))
    pts.sort(key=lambda p:p[1])
    for u,v in pts:
        x,y=cx+u*rx,cy+v*ry
        r=math.hypot(u,v)+1e-6
        a=math.atan2(v,u)
        ox,oy=math.cos(a)*r,math.sin(a)*r
        dx,dy=ox*(1-down),oy*(1-down)+down
        m=math.hypot(dx,dy)+1e-6; dx,dy=dx/m,dy/m
        L=random.uniform(*length)*(0.6+0.6*r)
        lf=1+contrast*(-(u*light[0]+v*light[1]))*0.6 - 0.25*r*r
        c=col(base,lf,jit)
        bend=random.uniform(-curl,curl)
        mx,my=x+dx*L*0.5-dy*L*bend, y+dy*L*0.5+dx*L*bend
        ex,ey=x+dx*L,y+dy*L
        add(f'<path d="M{x:.1f} {y:.1f}Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" stroke="{c}" stroke-width="{random.uniform(*width):.2f}" stroke-opacity="{random.uniform(*op):.2f}" fill="none" stroke-linecap="round"/>')

def fur_line(x0,y0,x1,y1,thick,n,base,length,width=(1.2,2.4),droop=0.35,jit=12):
    dx,dy=x1-x0,y1-y0; L0=math.hypot(dx,dy); tx,ty=dx/L0,dy/L0; nx,ny=-ty,tx
    for _ in range(n):
        t=random.random(); s=random.uniform(-1,1)
        x=x0+dx*t+nx*s*thick; y=y0+dy*t+ny*s*thick
        ddx,ddy=tx+nx*s*0.4, ty+ny*s*0.4+droop
        m=math.hypot(ddx,ddy); ddx/=m; ddy/=m
        L=random.uniform(*length)
        lf=1.15-0.35*((s+1)/2)
        c=col(base,lf,jit)
        b=random.uniform(-0.3,0.3)
        add(f'<path d="M{x:.1f} {y:.1f}Q{x+ddx*L/2-ddy*L*b:.1f} {y+ddy*L/2+ddx*L*b:.1f} {x+ddx*L:.1f} {y+ddy*L:.1f}" stroke="{c}" stroke-width="{random.uniform(*width):.2f}" stroke-opacity="0.85" fill="none" stroke-linecap="round"/>')

add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
add('''<defs>
<filter id="blur20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="blur6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="0.55"/></filter>
<filter id="blur1"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#55634a"/><stop offset="0.55" stop-color="#6d6a4c"/><stop offset="1" stop-color="#8a7350"/></linearGradient>
<radialGradient id="face" cx="50%" cy="42%" r="62%"><stop offset="0" stop-color="#f2b3a3"/><stop offset="0.6" stop-color="#d98a7d"/><stop offset="1" stop-color="#b9675e"/></radialGradient>
<radialGradient id="iris" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2a1608"/><stop offset="0.45" stop-color="#5a3414"/><stop offset="0.85" stop-color="#8a5a24"/><stop offset="1" stop-color="#2a1608"/></radialGradient>
<radialGradient id="plushface" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#e9c49a"/><stop offset="1" stop-color="#b98a5e"/></radialGradient>
<radialGradient id="vig" cx="50%" cy="45%" r="70%"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<radialGradient id="hand" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#c99a8c"/><stop offset="1" stop-color="#8a6458"/></radialGradient>
</defs>''')
# background: blurred zoo enclosure
add(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
add('<g filter="url(#blur20)">')
for _ in range(40):
    x,y=random.uniform(0,W),random.uniform(0,520); r=random.uniform(30,110)
    c=random.choice(["#7f8f5e","#4a5a3a","#9aa36f","#3d4a32","#b9b98a"])
    add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}" opacity="0.7"/>')
add('<rect x="0" y="560" width="800" height="440" fill="#8c7650"/>')
for _ in range(25):
    x,y=random.uniform(0,W),random.uniform(600,1000)
    add(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(40,120):.0f}" ry="{random.uniform(10,30):.0f}" fill="{random.choice(["#a58d5f","#6f5c3c","#b8a070"])}" opacity="0.7"/>')
add('</g>')
# straw on ground (sharp-ish)
for _ in range(500):
    x=random.uniform(0,W); y=random.uniform(800,1000); a=random.uniform(-0.5,0.5); L=random.uniform(15,50)
    add(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+math.cos(a)*L:.0f}" y2="{y+math.sin(a)*L:.0f}" stroke="{col((200,170,110),random.uniform(0.6,1.1),10)}" stroke-width="{random.uniform(1,2.5):.1f}" opacity="0.8" stroke-linecap="round"/>')
# ground shadow
add('<ellipse cx="440" cy="880" rx="300" ry="45" fill="#2a2015" opacity="0.5" filter="url(#blur20)"/>')

# ===== PLUSH ORANGUTAN =====
PL=(205,100,35)
add('<ellipse cx="530" cy="640" rx="175" ry="215" fill="#8a3e12" filter="url(#blur6)"/>')
add('<g filter="url(#soft)">');fur_ellipse(530,640,165,205,7000,PL,(12,28),down=0.75,width=(1,2.4),op=(0.4,0.85),curl=0.4,contrast=0.6);add('</g>')
# plush leg
add('<ellipse cx="600" cy="845" rx="90" ry="45" fill="#7a3510" filter="url(#blur6)"/>')
fur_ellipse(600,840,85,40,1400,PL,(8,16),down=0.6,width=(1,2.2),op=(0.4,0.85))
add('<ellipse cx="672" cy="855" rx="34" ry="24" fill="#a87a52" filter="url(#blur3)"/>')
# plush head
add('<ellipse cx="575" cy="375" rx="128" ry="118" fill="#8a3e12" filter="url(#blur6)"/>')
add('<g filter="url(#soft)">');fur_ellipse(575,375,122,112,4500,PL,(10,24),down=0.45,width=(1,2.2),op=(0.4,0.85),curl=0.4,contrast=0.6);add('</g>')
# plush face (velvety, stitched)
add('<ellipse cx="590" cy="395" rx="74" ry="80" fill="url(#plushface)" filter="url(#blur1)"/>')
add('<ellipse cx="590" cy="440" rx="46" ry="30" fill="#c9996a" filter="url(#blur3)"/>')
for ex in (563,617):
    add(f'<ellipse cx="{ex}" cy="378" rx="13" ry="10" fill="#8c6544" filter="url(#blur1)"/>')
    add(f'<circle cx="{ex}" cy="378" r="8" fill="#14100c"/><circle cx="{ex+3}" cy="375" r="2.5" fill="#fff" opacity="0.8"/>')
add('<ellipse cx="582" cy="428" rx="4" ry="3" fill="#5a3a22"/><ellipse cx="598" cy="428" rx="4" ry="3" fill="#5a3a22"/>')
add('<path d="M570 452 q20 8 40 0" stroke="#5a3a22" stroke-width="2.5" fill="none" stroke-linecap="round"/>')
add('<ellipse cx="590" cy="398" rx="62" ry="68" fill="url(#plushface)" opacity="0.55" filter="url(#blur3)"/>')

# ===== BABY MACAQUE =====
FUR=(150,128,108)
# tail
fur_line(250,800,175,770,6,160,FUR,(6,14),droop=0.1)
# body
add('<ellipse cx="335" cy="660" rx="118" ry="145" fill="#5a4a3c" filter="url(#blur6)"/>')
add('<g filter="url(#soft)">');fur_ellipse(335,660,112,140,7000,FUR,(9,20),down=0.8,width=(0.8,1.8),op=(0.4,0.85),contrast=0.7);add('</g>')
# legs
for (lx,ly) in ((285,800),(390,810)):
    add(f'<ellipse cx="{lx}" cy="{ly}" rx="62" ry="38" fill="#4f4034" filter="url(#blur3)"/>')
    fur_ellipse(lx,ly,58,34,1200,FUR,(6,14),down=0.6,width=(0.8,1.8),op=(0.4,0.85),contrast=0.5)
# feet
for (fx,fy,s) in ((240,832,-1),(440,842,1)):
    add(f'<ellipse cx="{fx}" cy="{fy}" rx="30" ry="15" fill="url(#hand)" filter="url(#blur1)"/>')
    for k in range(4):
        add(f'<ellipse cx="{fx+s*(14+k*0)+ (k-1.5)*9*s:.0f}" cy="{fy+8}" rx="5" ry="7" fill="#9a7062" filter="url(#blur1)"/>')

# arm 1 (far arm, lower) reaching around plush belly
fur_line(260,620,470,735,24,1400,FUR,(10,20),droop=0.25)
# hand 1 gripping plush
add('<ellipse cx="482" cy="735" rx="26" ry="20" fill="url(#hand)" filter="url(#blur1)"/>')
for k in range(4):
    add(f'<ellipse cx="{500+k*2}" cy="{720+k*11}" rx="13" ry="6" fill="#a07468" stroke="#6d4b42" stroke-width="0.8" filter="url(#blur1)"/>')
fur_ellipse(525,735,22,22,90,PL,(10,22),down=0.8,width=(1.5,3))

# arm 2 (near arm, upper) over plush chest
fur_line(380,560,520,600,28,1500,FUR,(10,22),droop=0.3)
add('<ellipse cx="535" cy="603" rx="28" ry="22" fill="url(#hand)" filter="url(#blur1)"/>')
for k in range(4):
    add(f'<ellipse cx="{555+k*1}" cy="{588+k*11}" rx="14" ry="6.5" fill="#a87a6d" stroke="#6d4b42" stroke-width="0.8" filter="url(#blur1)"/>')
fur_ellipse(580,600,22,25,110,PL,(12,24),down=0.8,width=(1.5,3))

# head
HX,HY=322,420
add(f'<ellipse cx="{HX}" cy="{HY}" rx="135" ry="128" fill="#4e3f33" filter="url(#blur6)"/>')
# ears
for ex in (HX-118,HX+118):
    add(f'<ellipse cx="{ex}" cy="{HY+18}" rx="24" ry="30" fill="#c58a7c" filter="url(#blur1)"/>')
    add(f'<ellipse cx="{ex}" cy="{HY+20}" rx="12" ry="18" fill="#8f5a50" filter="url(#blur3)"/>')
add('<g filter="url(#soft)">');fur_ellipse(HX,HY-8,130,122,9000,FUR,(8,22),down=0.35,width=(0.7,1.7),op=(0.4,0.85),curl=0.35,contrast=0.8);add('</g>')
# crown tuft

# face skin (heart-shaped, pink)
FX,FY=HX,HY+25
add(f'<path d="M{FX} {FY-52} C{FX-30} {FY-80} {FX-95} {FY-70} {FX-92} {FY-5} C{FX-90} {FY+55} {FX-45} {FY+92} {FX} {FY+95} C{FX+45} {FY+92} {FX+90} {FY+55} {FX+92} {FY-5} C{FX+95} {FY-70} {FX+30} {FY-80} {FX} {FY-52}Z" fill="url(#face)" filter="url(#blur1)"/>')
# brow ridge shading and forehead fur fringe
add(f'<ellipse cx="{FX}" cy="{FY-38}" rx="70" ry="16" fill="#a8615a" opacity="0.5" filter="url(#blur6)"/>')
# eye sockets
for s in (-1,1):
    ex=FX+s*36; ey=FY-12
    add(f'<ellipse cx="{ex}" cy="{ey}" rx="30" ry="24" fill="#9c5850" opacity="0.75" filter="url(#blur6)"/>')
    add(f'<ellipse cx="{ex}" cy="{ey}" rx="19" ry="16" fill="#1a0e08"/>')
    add(f'<ellipse cx="{ex}" cy="{ey+1}" rx="15" ry="14" fill="url(#iris)"/>')
    add(f'<circle cx="{ex}" cy="{ey+1}" r="7" fill="#070403"/>')
    add(f'<ellipse cx="{ex+s*-5}" cy="{ey-5}" rx="4.5" ry="3.5" fill="#fff" opacity="0.9"/>')
    add(f'<circle cx="{ex+s*5}" cy="{ey+7}" r="1.6" fill="#fff" opacity="0.5"/>')
    # upper lid
    add(f'<path d="M{ex-21} {ey-2} Q{ex} {ey-22} {ex+21} {ey-2}" stroke="#7a3f38" stroke-width="3" fill="none" filter="url(#blur1)"/>')
    add(f'<path d="M{ex-18} {ey+12} Q{ex} {ey+22} {ex+18} {ey+12}" stroke="#b06a60" stroke-width="2" fill="none" opacity="0.7" filter="url(#blur1)"/>')
# muzzle
add(f'<ellipse cx="{FX}" cy="{FY+45}" rx="44" ry="36" fill="#e6a598" opacity="0.8" filter="url(#blur6)"/>')
add(f'<path d="M{FX-4} {FY+5} Q{FX} {FY+28} {FX-2} {FY+30}" stroke="#a8605a" stroke-width="2" fill="none" opacity="0.6" filter="url(#blur1)"/>')
for s in (-1,1):
    add(f'<ellipse cx="{FX+s*8}" cy="{FY+33}" rx="5" ry="3.5" fill="#5c2c28" transform="rotate({s*25} {FX+s*8} {FY+33})"/>')
add(f'<path d="M{FX-26} {FY+58} Q{FX-10} {FY+64} {FX} {FY+60} Q{FX+10} {FY+64} {FX+26} {FY+58}" stroke="#7a3a35" stroke-width="2.6" fill="none" stroke-linecap="round" filter="url(#blur1)"/>')
add(f'<ellipse cx="{FX}" cy="{FY+72}" rx="16" ry="6" fill="#c98078" opacity="0.6" filter="url(#blur3)"/>')
# fine fur fringe around face edges
for _ in range(700):
    t=random.uniform(0,2*math.pi)
    rx,ry=94,(86 if math.sin(t)<0 else 98)
    x=FX+math.cos(t)*rx*random.uniform(0.92,1.04); y=FY+math.sin(t)*ry*random.uniform(0.92,1.04)
    dx,dy=-math.cos(t)*0.6,-math.sin(t)*0.6+0.2
    L=random.uniform(5,12)
    add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx*L:.1f}" y2="{y+dy*L:.1f}" stroke="{col(FUR,1.1,15)}" stroke-width="1" opacity="0.7" stroke-linecap="round"/>')
# sparse whiskers on face
for _ in range(60):
    x=FX+random.uniform(-60,60); y=FY+random.uniform(25,80)
    add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+random.uniform(-4,4):.1f}" y2="{y+random.uniform(3,7):.1f}" stroke="#d8c4b4" stroke-width="0.7" opacity="0.5"/>')

# rim light from upper-left
add('<ellipse cx="230" cy="330" rx="90" ry="60" fill="#fff4dc" opacity="0.10" filter="url(#blur20)"/>')
# vignette + grain
add(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
add(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="0.08" style="mix-blend-mode:overlay"/>')
add('</svg>')
open('/home/user/Francesco-/immagini/punch-realistico.svg','w').write("\n".join(out))
