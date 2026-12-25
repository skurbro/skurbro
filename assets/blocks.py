"""Usage: python3 blocks.py github-snake.svg OUT_DIR
Draws the whole profile: project windows (stack.py), tech map, activity city and link buttons. Edit LINES and BUTTONS. No dependencies."""
import random
from datetime import date,timedelta
from stack import *
import stats
CREAM,DK='#fff0ea','#a8392a'
LINES=[('security',HOT,['Linux','Nginx','ModSecurity','Suricata']),('web',CREAM,['TypeScript','React','Electron','Node.js']),('backend',OR,['Python','FastAPI','PostgreSQL','Redis']),('systems',DK,['Rust','Docker'])]
BUTTONS=[('site','skurbro.dev'),('metaray','metaray'),('vault','password manager'),('linkedin','linkedin')]
FONTS=''.join(f"@font-face{{font-family:C;font-weight:{k};src:url(data:font/woff2;base64,{base64.b64encode((here/f'chakra-{k}.woff2').read_bytes()).decode()})}}" for k in(500,700))+"text{font-family:C,'Segoe UI',Arial,sans-serif}"
def page(W,H,title,css,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="a"><title id="a">{title}</title><style>{FONTS}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs><linearGradient id="t" x2="1"><stop stop-color="{D1}"/><stop offset="1" stop-color="{K}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="{K}"/>{body}</svg>'
ICON={'04':f'<path d="M22 30v-6M29 30v-10M36 30V13" stroke="{K}" stroke-width="4"/><path d="M20 18l7-6" stroke="{TX}" stroke-width="2.4"/>','02':f'<path d="M20 28h5l8-13h5" stroke="{K}" stroke-width="2.6" fill="none"/><circle cx="29" cy="21.500" r="3.400" fill="{TX}" stroke="{K}" stroke-width="1.500"/>','03':f'<path d="M21 18v-5h5M32 13h5v5M37 24v5h-5M26 29h-5v-5" stroke="{K}" stroke-width="2.4" fill="none"/><rect x="26.500" y="18.500" width="5" height="5" fill="{TX}"/>'}
def head(W,no,title,right):
    return f'<rect width="{W}" height="42" fill="url(#t)"/><rect x="16" y="8" width="26" height="26" fill="{HOT}"/>{ICON[no]}'+tx(52,27.5,title,19,w=700)+tx(W-16,27,right,14.5,MU,'end')+f'<path d="M0 42H{W}" stroke="{HOT}"/>'
def grid(x,y,X,Y,q=38):
    return ''.join(f'<path d="M{a} {y}V{Y}" stroke="#fff" opacity=".07"/>' for a in range(x,X+1,q))+''.join(f'<path d="M{x} {b}H{X}" stroke="#fff" opacity=".07"/>' for b in range(y,Y+1,q))
def pill(x,y,s,c,a='start'):
    w=len(s)*8.4+18;x=x-w/2 if a=='middle' else x
    return f'<rect x="{x:.0f}" y="{y-12}" width="{w:.0f}" height="24" fill="{c}"/>'+tx(x+w/2,y+5,s,15,K if c!=DK else TX,'middle',700)
def stop(x,y,c,s,lx,ly,a='middle'):return f'<circle cx="{x}" cy="{y}" r="8" fill="{K}" stroke="{c}" stroke-width="4"/>'+tx(lx,ly,s,15.5,TX,a,700,f'paint-order="stroke" stroke="{K}" stroke-width="5"')
def hub(x,y):return f'<circle class="pu" cx="{x}" cy="{y}" r="34" fill="none" stroke="{HOT}" stroke-width="2"/><rect x="{x-24}" y="{y-24}" width="48" height="48" fill="{HOT}" stroke="{K}" stroke-width="5"/><path d="M{x-13} {y-11}l11 11-11 11M{x+1} {y+12}h13" stroke="{TX}" stroke-width="5" fill="none"/>'
PU='.pu{transform-box:fill-box;transform-origin:center;animation:pu 2.8s ease-out infinite}@keyframes pu{from{transform:scale(.6);opacity:1}to{transform:scale(1.7);opacity:0}}'
def rail(c,d,dur,k=2):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="11"/><path d="{d}" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>',''.join(f'<circle r="3.6" fill="{K if c==CREAM else CREAM}"><animateMotion dur="{dur}s" begin="-{dur*i/k:.1f}s" repeatCount="indefinite" path="{d}"/></circle>' for i in range(k))
def metro(mob):
    if mob:
        W,H=440,520;hx,hy=220,108;xs=[62,168,274,380];R=[];S=[]
        for (n_,c,st),x,j in zip(LINES,xs,range(4)):
            d=f'M{hx+(j-1.5)*12:.0f} {hy}V{hy+36}L{x} {hy+82}V{230+74*(len(st)-1)}';R.append(rail(c,d,4+len(st)*.7));S.append(pill(x,196,n_,c,'middle')+''.join(stop(x,240+74*i,c,s,x,264+74*i) for i,s in enumerate(st)))
        R=[(a.replace('V452','V462').replace('V304','V314'),b) for a,b in R]
    else:
        W,H=880,336;hx,hy=440,192;R=[];S=[];ys=[92,192,292]
        for (n_,c,st),y,o in zip(LINES[:3],ys,(-9,0,9)):
            d=f'M24 {y}H{278}L{278+abs(hy+o-y)} {hy+o}H{602-abs(hy+o-y)}L602 {y}H856';R.append(rail(c,d,8+o/9,3));S.append(pill(24,y,n_,c)+''.join(stop(x,y,c,s,x,y+28 if y<250 else y-17) for x,s in zip((165,258,660,782),st)))
        n_,c,st=LINES[3];R.append(rail(c,f'M{hx} 62V322',5));S.append(pill(hx,66,n_,c,'middle')+stop(hx,112,c,st[0],hx+16,117,'start')+stop(hx,288,c,st[1],hx+16,293,'start'))
    return page(W,H,'Tech map: '+', '.join(s for l in LINES for s in l[2]),PU,grid(16,42,W-16,H)+''.join(a for a,_ in R)+''.join(b for _,b in R)+''.join(S)+hub(hx,hy)+head(W,'02','stack',f'{sum(len(l[2]) for l in LINES)} stations, {len(LINES)} lines'))
def city(mob):
    r=random.Random(12);NW=max(c[0] for c in cells)+1;show=26 if mob else NW;W=440 if mob else 880;cw,chh=(13.2,27) if mob else (13.55,25);every=9;av,hv=(22,34)
    cols=[NW-show+i for i in range(show)];xs={};x=(W-(show*cw+((show-1)//every)*av))/2;roads=[]
    for i,w in enumerate(cols):
        if i and i%every==0:roads.append(x+av/2-1);x+=av
        xs[w]=x;x+=cw
    x0,x1=xs[cols[0]],x;y0=78;yr=lambda d:y0+d*chh+(hv if d>3 else 0);yb=yr(6)+chh;H=int(yb+34);mid=y0+4*chh+hv/2
    o=[f'<rect y="42" width="{W}" height="{H-42}" fill="#0b0405"/><path d="M0 {mid}H{W}" stroke="{MU}" stroke-dasharray="9 8" opacity=".4"/>']+[f'<path d="M{q:.1f} 42V{yb+8:.0f}" stroke="{MU}" stroke-dasharray="9 8" opacity=".3"/>' for q in roads]
    roof=['#1c0806','#5a120b','#a51c0e',HOT,OR];wk={}
    for w,d,l in cells:
        if w not in xs:continue
        wk[w]=wk.get(w,0)+l;X,Y=xs[w]+.8,yr(d)+1;a,b=cw-1.8,chh-2.4
        if l:o.append(f'<path d="M{X:.1f} {Y:.1f}h{a:.1f}l{l*2} {l*2}v{b:.1f}h{-a:.1f}l{-l*2} {-l*2}Z" fill="#000" opacity=".75"/>')
        o.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{a:.1f}" height="{b:.1f}" fill="{roof[l]}"/>')
        if l:
            o.append(f'<path d="M{X:.1f} {Y+b:.1f}V{Y:.1f}H{X+a:.1f}" stroke="#fff" opacity=".28" fill="none"/>');m=r.random()
            o.append(f'<rect x="{X+2.4+m*2:.1f}" y="{Y+4+m*8:.1f}" width="4.6" height="5.4" fill="#000" opacity=".35"/>')
        elif r.random()<.3:o.append(f'<rect x="{X+2.5:.1f}" y="{Y+5:.1f}" width="6" height="9" fill="#2b0d0a"/>')
    td=date.today();sun=td-timedelta(days=(td.weekday()+1)%7);last=None
    for i,w in enumerate(cols):
        m=sun-timedelta(weeks=NW-1-w)
        if last is not None and m.month!=last and i<show-1:o.append(tx(xs[w],yb+22,m.strftime('%b'),13.5,MU))
        last=m.month
    bw=max(wk,key=wk.get);bx=xs[bw]-4;s=cw+7;bh=yb-y0+7
    o.append(f'<path class="lk" d="M{bx:.1f} {y0+7}V{y0-5}H{bx+8:.1f}M{bx+s-8:.1f} {y0-5}H{bx+s:.1f}V{y0+7}M{bx+s:.1f} {yb-8}V{yb+3}H{bx+s-8:.1f}M{bx+8:.1f} {yb+3}H{bx:.1f}V{yb-8}" fill="none" stroke="{TX}" stroke-width="2.4"/>'+tx(min(bx+s,W-14),y0-11,'best week',14,TX,'end',700))
    def car(p,d,b,lab,c,me=0):
        z=15 if me else 11;f=f'<rect x="-8" y="-4.500" width="16" height="9" rx="2" fill="{TX if me else MU}"/>'
        t=f'<path d="M{-z} {5-z}V{-z}H{5-z}M{z-5} {-z}H{z}V{5-z}M{z} {z-5}V{z}H{z-5}M{5-z} {z}H{-z}V{z-5}" fill="none" stroke="{c}" stroke-width="{2.6 if me else 1.6}"/>'
        q=(f'<rect x="-52" y="-42" width="104" height="22" fill="{TX}"/>'+tx(0,-26,lab,15,'#b3150a','middle',700)) if me else tx(z+5,5,lab,13,TX,w=700,e=f'paint-order="stroke" stroke="{K}" stroke-width="4"')
        return f'<g>{f}{t}{q}<animateMotion dur="{d}s" begin="-{b}s" repeatCount="indefinite" path="{p}"/></g>'
    k=1 if not mob else .6
    for i,q in enumerate(roads):o.append(f'<g>'+f'<rect x="-4.500" y="-8" width="9" height="16" rx="2" fill="{MU}"/><rect x="-11" y="-13" width="22" height="26" fill="none" stroke="{OR}" stroke-width="1.5"/><animateMotion dur="{11+i*2}s" begin="-{i*3.1+2:.1f}s" repeatCount="indefinite" path="M{q+(5 if i%2 else -5):.1f} {"-20" if i%2 else H+20}V{H+20 if i%2 else "-20"}"/></g>')
    o+=[car(f'M{W+70} {mid-8}H-90',17*k,3*k,'car 0.95',OR),car(f'M{W+70} {mid-8}H-90',17*k,11*k,'van 0.91',OR),car(f'M-90 {mid+9}H{W+90}',15*k,1.5*k,'car 0.97',OR),car(f'M-70 {mid+9}H{W+70}',19*k,8.5*k,'skurbro 0.99',TX,1)]
    o.append(f'<rect class="sc" y="42" width="2" height="{H-42}" fill="{HOT}"/>')
    css=f'.lk{{animation:lk 1.4s ease-in-out infinite alternate}}@keyframes lk{{to{{opacity:.35}}}}.sc{{opacity:.6;animation:sc 9s linear infinite}}@keyframes sc{{to{{transform:translateX({W}px)}}}}'
    return page(W,H,f'Activity over a year as a city seen from above: {active} active days',css,''.join(o)+head(W,'03','activity' if mob else 'activity, seen from above',f'{active} active days'))
dm=lambda x,y=False:f'{x.strftime("%b")} {x.day}'+(f', {x.year}' if y else '')
def roll(x,y,num,fs,f):
    w=fs*.6;h=fs*1.15;L=str(num);x0=x-w*len(L)/2;o=[]
    for i,c in enumerate(L):
        seq=[(int(c)+k)%10 for k in(4,7,2,9,5)]+[c]
        o.append(f'<clipPath id="r{int(x)}{i}"><rect x="{x0+i*w-2:.1f}" y="{y-fs*.86:.1f}" width="{w+4:.1f}" height="{fs*.98:.1f}"/></clipPath><g clip-path="url(#r{int(x)}{i})"><g class="ro" style="--h:{h:.1f}px;animation-delay:{i*.14:.2f}s">'+''.join(tx(x0+i*w+w/2,y-(5-k)*h,q,fs,f,'middle',700) for k,q in enumerate(seq))+'</g></g>')
    return ''.join(o)
def numbers(mob):
    d=stats.load() if not hasattr(stats,'got') else stats.got;stats.got=d
    W,H=(440,560) if mob else (880,282);o=[grid(16,42,W-16,H)]
    cx,cy=(220,158) if mob else (440,150);R=78;rec=d['cur'] and d['cur']==d['best']
    # streak in the crosshair
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{D0}" stroke="{D2}" stroke-width="9"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{HOT}" stroke-width="9" pathLength="100" stroke-dasharray="{100*d["cur"]/max(1,d["best"]):.1f} 100" transform="rotate(-90 {cx} {cy})"/><g class="tn" style="transform-origin:{cx}px {cy}px"><circle cx="{cx}" cy="{cy}" r="{R+13}" fill="none" stroke="{OR}" stroke-width="2.5" pathLength="100" stroke-dasharray="14 11"/></g>'
     +''.join(f'<path d="M{cx} {cy-R-26}v12" stroke="{TX}" stroke-width="2.5" transform="rotate({a} {cx} {cy})"/>' for a in(0,90,180,270)))
    o.append(roll(cx,cy+15,d['cur'],58,TX)+tx(cx,cy+40,'day streak',15.5,MU,'middle',700))
    cap='longest ever' if rec else f'record is {d["best"]} days'
    run=d['cur_run'] or d['best_run'];w=len(cap)*8+20
    # total
    def total(x,y,a):
        return roll(x,y,d['total'],62,TX)+tx(x,y+26,'contributions',17,MU,'middle',700)
    rows=[('since',dm(d['since'],True)),('record streak',f'{d["best"]} days'),('best day',f'{d["top"][1]}, {dm(d["top"][0],True)}')]
    def facts(x,y,w):return ''.join(tx(x,y+i*28,a,15,MU)+tx(x+w,y+i*28,b,15,TX,'end',700)+(f'<path d="M{x} {y+i*28+9}h{w}" stroke="{D2}"/>' if i<2 else '') for i,(a,b) in enumerate(rows))
    ys=list(d['years'].items())[-7:];mx=max(v for _,v in ys) or 1
    def bars(x,y,w,h):
        b=w/len(ys);q=[]
        for i,(k,v) in enumerate(ys):
            z=max(2,v/mx*h);X=x+i*b+4;now=i==len(ys)-1
            q.append(f'<rect class="gr" style="animation-delay:{i*.1:.1f}s" x="{X:.1f}" y="{y-z:.1f}" width="{b-8:.1f}" height="{z:.1f}" fill="{HOT if now else "#7d1a10"}"/>'+tx(X+(b-8)/2,y-z-7,v,14 if not now else 17,TX if now else MU,'middle',700)+tx(X+(b-8)/2,y+18,f"'{k%100:02d}",13.5,MU,'middle'))
        return ''.join(q)+f'<path d="M{x} {y+.5}h{w}" stroke="{HOT}"/>'
    badge=lambda y:f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w}" height="22" fill="{TX if rec else D2}"/>'+tx(cx,y+15.5,cap,14.5,'#b3150a' if rec else TX,'middle',700)
    if mob:o+=[badge(256),total(112,360,0),facts(214,326,206),bars(20,524,400,92)]
    else:o+=[badge(248),total(166,126,0),facts(36,190,260),bars(590,242,270,142)]
    css='.tn{animation:tn 24s linear infinite}@keyframes tn{to{transform:rotate(360deg)}}.ro{animation:ro 1.6s cubic-bezier(.2,.8,.2,1) both}@keyframes ro{from{transform:translateY(calc(var(--h)*5))}}.gr{transform-box:fill-box;transform-origin:bottom;animation:gr .9s cubic-bezier(.2,.8,.2,1) both}@keyframes gr{from{transform:scaleY(0)}}'
    right=f'{dm(run[0])} to {dm(run[1])}' if d['cur'] else f'updated {dm(d["today"])}'
    return page(W,H,f'{d["total"]} contributions since {dm(d["since"],True)}, current streak {d["cur"]} days, longest streak {d["best"]} days',css,''.join(o)+head(W,'04','contributions','streak '+right if d['cur'] else right))
def button(name):
    W,H=205,50
    return page(W,H,name,'',f'<rect x=".7" y=".7" width="{W-1.4}" height="{H-1.4}" fill="{D1}" stroke="{HOT}" stroke-width="1.4"/><rect width="7" height="{H}" fill="{HOT}"/>'+tx(20,31.5,name,17.5 if len(name)<14 else 16,w=700)+f'<path d="M{W-27} 31l11-11M{W-25} 20h9v9" fill="none" stroke="{OR}" stroke-width="2.6"/>')
for f,s in[('tech',metro(0)),('tech-mobile',metro(1)),('stats',numbers(0)),('stats-mobile',numbers(1)),('city',city(0)),('city-mobile',city(1))]+[(f'link-{a}',button(b)) for a,b in BUTTONS]:open(f'{out}/{f}.svg','w').write(s)
