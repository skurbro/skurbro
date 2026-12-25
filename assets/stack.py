"""Usage: python3 stack.py github-snake.svg OUT_DIR
Red windows sliding down a diagonal, one project each. The strip on top is real weekly activity from the SVG made by Platane/snk.
Edit WIN to change projects. No dependencies."""
import os,re,sys,math,base64,pathlib,shutil
src=open(sys.argv[1]).read();out=sys.argv[2];here=pathlib.Path(__file__).parent
# Platane/snk runs in Docker as root, so its folder is read-only for us: swap it for our own copy
if pathlib.Path(out).is_dir() and not os.access(out,os.W_OK):
    old=out.rstrip('/')+'-snk';os.rename(out,old);shutil.copytree(old,out,copy_function=shutil.copyfile)
lev={k:int(n) for k,n in re.findall(r'\.c\.(c[0-9a-z]+)\{fill:var\(--c(\d)\)',src)}
cells=[((int(x)-2)//16,(int(y)-2)//16,lev.get(c,0)) for c,x,y in re.findall(r'<rect class="c ?(c[0-9a-z]+)?" x="(-?\d+)" y="(-?\d+)"',src)]
assert len(cells)>300,'unexpected snake SVG format'
cells.sort();days=[c[2] for c in cells];active=sum(d>0 for d in days)
# name, kind, status, description, facts, drawing
WIN=[('kiroshi','security','in progress','Attack surface and threat intelligence platform. See what you expose before someone else does.',[('plugins','42 native'),('stack','Python, FastAPI')],'radar'),
('quant','trading','in progress','My own systematic trading desk: research, risk and execution in one terminal.',[('engine','NautilusTrader'),('stack','Python, Polars')],'candles'),
('relic','agent tooling','in progress','A board for running several AI coding agents at once, each in its own live terminal.',[('core','Rust daemon'),('stack','TypeScript, Rust')],'terms'),
('metaray','web','live','Change where, when and on which phone a photo was taken, right in your browser.',[('uploads','none'),('stack','JS, WebAssembly')],'map'),
('password manager','security','public','Self-hosted vault with a web UI and a CLI. Every field is encrypted on its own.',[('crypto','AES-256-GCM'),('key','Argon2id')],'key')]
n=len(WIN);S=4.6;T=S*n
K,D0,D1,D2,HOT,OR,TX,MU='#060304','#1d0403','#3d0805','#7d120a','#ee2410','#ff7a3c','#fff0ea','#e09a8c'
def tx(x,y,s,fs=14,f=TX,a='start',w=500,e=''):return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" fill="{f}" text-anchor="{a}" font-weight="{w}" {e}>{s}</text>'
def wrap(s,m):
    r=['']
    for w in s.split():
        if len(r[-1])+len(w)+1>m:r.append(w)
        else:r[-1]=(r[-1]+' '+w).strip()
    return r
def art(k):
    if k=='radar':return f'<g fill="none" stroke="{HOT}" stroke-width="1.6"><circle r="58"/><circle r="38" opacity=".7"/><circle r="18" opacity=".5"/><path d="M-66 0H66M0-66V66" opacity=".35"/></g><g class="sp"><path d="M0 0L58 0A58 58 0 0 0 41-41Z" fill="{HOT}" opacity=".45"/></g><g fill="{TX}"><circle cx="24" cy="-30" r="3"/><circle cx="-34" cy="-12" r="3"/><circle cx="-10" cy="36" r="3"/></g><path d="M34 14h12v12h-12Z" fill="none" stroke="{OR}" stroke-width="2"/>'
    if k=='candles':return ''.join(f'<path d="M{-60+i*15} {a-9}V{b+8}" stroke="{MU}"/><rect x="{-65+i*15}" y="{a}" width="10" height="{b-a}" fill="{HOT if u else D0}" stroke="{HOT}"/>' for i,(a,b,u) in enumerate([(22,44,1),(10,30,1),(16,36,0),(-2,24,1),(-18,4,1),(-12,8,0),(-34,-8,1),(-46,-24,1),(-40,-20,0)]))+f'<path d="M-68-24H68" stroke="{OR}" stroke-dasharray="4 4"/>'
    if k=='terms':return ''.join(f'<g transform="translate({x} {y})"><rect width="74" height="46" fill="{D0}" stroke="{HOT}" stroke-width="1.6"/><rect width="74" height="8" fill="{HOT}"/><path d="M8 18l5 4-5 4M18 27h{a}M8 36h{b}" fill="none" stroke="{MU}" stroke-width="1.8"/></g>' for x,y,a,b in[(-66,-58,28,40),(-8,-24,18,50),(-52,12,36,30)])
    if k=='map':return f'<g fill="none" stroke="{HOT}" stroke-width="1.5"><path d="M-66 34L-22 14L22 34L66 14M-66 8L-22-12L22 8L66-12M-66 60L-22 40L22 60L66 40M-66 8V60M-22-12V40M22 8V60M66-12V40" opacity=".6"/></g><path d="M14-58a19 19 0 0 1 19 19c0 14-19 33-19 33s-19-19-19-33a19 19 0 0 1 19-19Z" fill="{HOT}"/><circle cx="14" cy="-39" r="7" fill="{D0}"/>'
    return f'<g fill="none" stroke="{HOT}" stroke-width="7"><circle cx="-32" r="25"/><path d="M-7 0H64V22M42 0V16"/></g><circle cx="-32" r="8" fill="{OR}"/>'
DIM=[0,.26,.4,.5,.58]
def window(i,w,h,mob,c,z):
    nm,kd,stt,ds,fc,dr=WIN[i]
    o=[f'<path d="M0 0H{w}V{h-16}L{w-16} {h}H0Z" fill="{D0}" stroke="{HOT}" stroke-width="1.4"/><path d="M0 30H{w}V{h-16}L{w-16} {h}H0Z" fill="url(#w)"/>']
    b0=[f'<g class="c y" style="animation-name:{c}y{i};opacity:{1 if i==0 and not z else 0}">'];top=[
     f'<rect width="{w}" height="30" fill="{HOT}"/><rect width="38" height="30" fill="{TX}"/>'+tx(19,21,f'0{i+1}',17,'#b3150a','middle',700)+tx(48,21,nm,18,TX,w=700)+tx(w-12,20.5,stt,14,TX,'end',700),f'<path d="M0 30V{h}" stroke="{HOT}" stroke-width="5"/>']
    for j in range(1,int(w//40)):o.append(f'<path d="M{j*40} 30V{h if j*40<w-16 else h-16}" stroke="{HOT}" opacity=".09"/>')
    fr=o;o=b0
    if mob:
        y=62
        for l in wrap(ds,int((w-36)/7.6)):o.append(tx(18,y,l,15.5));y+=21
        y=h-22-26*len(fc)+18
        o.append(f'<g transform="translate({w-76} {h-78}) scale(.85)">{art(dr)}</g>');fw=w-172
    else:
        y=64
        for l in wrap(ds,34):o.append(tx(20,y,l,16.5));y+=23
        o.append(f'<g transform="translate({w-92} {h/2+15:.0f})">{art(dr)}</g>');fw=232;y=h-26-27*(len(fc)-1)
    for a,b in fc:o.append(f'<path d="M18 {y-18:.0f}h{fw}" stroke="{D2}"/>'+tx(18,y,a,14,MU)+tx(18+fw,y,b,14,TX,'end',700));y+=27 if not mob else 26
    sh=f'<path class="c" style="animation-name:{c}d{i};opacity:{0 if z else DIM[i]}" d="M-3-1H{w+1}V{h-16}L{w-16} {h+1}H-3Z" fill="{K}"/>'
    return ''.join(fr+top+o)+'</g>'+sh
def build(W,H,mob):
    w,h,x0,y0,sx,sy,gx,gy,gb=(336,262,86,232,16,33,16,92,H-16) if mob else (460,226,392,238,82,34,40,92,H-22)
    css=[];p=100/n;tr=lambda d:f'transform:translate({-sx*d:.0f}px,{-sy*d:.0f}px);opacity:1'
    IN=f'transform:translate({-sx*5}px,{-sy*5}px);opacity:0';OUT=f'transform:translate({130 if not mob else 70}px,{100 if not mob else 90}px);opacity:0'
    A,B=[],[]
    for i in range(n):
        k=''.join(f'{s*p:.2f}%,{(s+1)*p-4.2:.2f}%{{{tr(i-s)}}}' for s in range(i+1));A.append(k+f'{(i+1)*p:.2f}%{{{OUT}}}'+(f'100%{{{OUT}}}' if i<n-1 else ''))
        k=f'0%,{(i+1)*p-4.2:.2f}%{{{IN}}}'
        for s in range(i+1,n):k+=f'{s*p:.2f}%,{(s+1)*p-4.2:.2f}%{{{tr(i+n-s)}}}'
        B.append(k+f'100%{{{tr(i)}}}')
        for nmx,val,oe in(('d',lambda d:DIM[d],.58),('y',lambda d:1 if d==0 else 0,0)):
            css.append(f'@keyframes a{nmx}{i}{{'+''.join(f'{q*p:.2f}%,{(q+1)*p-4.2:.2f}%{{opacity:{val(i-q)}}}' for q in range(i+1))+f'100%{{opacity:{val(0)}}}}}')
            css.append(f'@keyframes b{nmx}{i}{{0%,{(i+1)*p-4.2:.2f}%{{opacity:{oe}}}'+''.join(f'{q*p:.2f}%,{(q+1)*p-4.2:.2f}%{{opacity:{val(i+n-q)}}}' for q in range(i+1,n))+f'100%{{opacity:{val(i)}}}}}')
        css.append(f'@keyframes a{i}{{{A[i]}}}@keyframes b{i}{{{B[i]}}}')
    o=[f'<defs><linearGradient id="w" x2="1" y2="1"><stop stop-color="{D2}" stop-opacity="1"/><stop offset=".6" stop-color="{D1}" stop-opacity="1"/><stop offset="1" stop-color="{D0}"/></linearGradient><linearGradient id="t" x2="1"><stop stop-color="{D1}"/><stop offset="1" stop-color="{K}"/></linearGradient><clipPath id="g"><rect x="{gx}" y="{gy}" width="{W-gx-16}" height="{gb-gy}"/></clipPath></defs><rect width="{W}" height="{H}" fill="{K}"/><rect width="{W}" height="74" fill="url(#t)"/>',
     f'<rect x="16" y="13" width="26" height="26" fill="{HOT}"/><path d="M23 20l6 6-6 6M30 33h7" stroke="{K}" stroke-width="3" fill="none"/>'+tx(52,34,'skurbro',24,w=700)+tx(W-16,32,'Tallinn' if mob else 'cybersecurity engineering, Tallinn',15,MU,'end')]
    bw=(W-32)/len(days)
    for i,d in enumerate(days):o.append(f'<rect x="{16+i*bw:.1f}" y="{[63,58,55,51,47][d]}" width="{max(.8,bw-.7):.1f}" height="{[2,7,10,14,18][d]}" fill="{[D2,"#c4200f",HOT,OR,TX][d]}"/>')
    o.append(f'<path d="M0 74H{W}" stroke="{HOT}"/>')
    for i in range(int((W-gx-16)//38)+1):o.append(f'<path d="M{gx+i*38} {gy}V{gb}" stroke="#fff" opacity=".1"/>')
    for j in range(int((gb-gy)//38)+1):o.append(f'<path d="M{gx} {gy+j*38}H{W-16}" stroke="#fff" opacity=".1"/>'+('' if mob else tx(gx-9,gy+j*38+4,f'{j:02d}',11,MU,'end')))
    o.append(f'<rect x="{gx}" y="{gy}" width="{W-gx-16}" height="{gb-gy}" fill="none" stroke="{TX}" stroke-opacity=".55"/>')
    if not mob:o.append(tx(W-30,gy+27,f'{active} active days, last 12 months',14,MU,'end'))
    o.append('<g clip-path="url(#g)">')
    for q in(0,1):
        cx,cy=[(0,0),(w,h-16)][q]
        o.append(f'<path class="gd" d="M{x0+cx-sx*8} {y0+cy-sy*8}L{x0+cx+sx*5} {y0+cy+sy*5}" stroke="{HOT}" stroke-dasharray="3 7" opacity=".5"/>')
    for z,c in((1,'b'),(0,'a')):
        for i in reversed(range(n)):o.append(f'<g transform="translate({x0} {y0})"><g class="c {"s0" if z else ""}" style="animation-name:{c}{i};{tr(i) if not z else IN}">{window(i,w,h,mob,c,z)}</g></g>')
    o.append('</g>')
    f=lambda k:base64.b64encode((here/f'chakra-{k}.woff2').read_bytes()).decode()
    st=''.join(f"@font-face{{font-family:C;font-weight:{k};src:url(data:font/woff2;base64,{f(k)})}}" for k in(500,700))+f"text{{font-family:C,'Segoe UI',Arial,sans-serif}}.c{{animation:{T}s cubic-bezier(.7,0,.15,1) infinite both}}.sp{{animation:sp 4s linear infinite}}@keyframes sp{{to{{transform:rotate(360deg)}}}}.gd{{animation:gd 1.2s linear infinite}}@keyframes gd{{to{{stroke-dashoffset:-10}}}}"+''.join(css)+'@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="a"><title id="a">skurbro: project windows for kiroshi, quant, relic, metaray and password manager</title><style>{st}</style>{"".join(o)}</svg>'
open(out+'/stack.svg','w').write(build(880,500,False));open(out+'/stack-mobile.svg','w').write(build(440,524,True))
