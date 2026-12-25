"""Contribution counts for the stats block: GraphQL with GITHUB_TOKEN, then the public calendar page, then the saved copy."""
import json,os,re,sys,pathlib,urllib.request
from datetime import date,datetime,timedelta,timezone
USER=os.environ.get('GITHUB_REPOSITORY_OWNER') or 'skurbro'
SAVED=pathlib.Path(__file__).parent/'contributions.json'
def _get(url,data=None,head={}):
    return urllib.request.urlopen(urllib.request.Request(url,data=data,headers={'User-Agent':'profile-readme',**head}),timeout=30).read().decode()
def _graphql(token,ask=_get):
    def q(body):
        r=json.loads(ask('https://api.github.com/graphql',json.dumps({'query':body}).encode(),{'Authorization':'bearer '+token,'Content-Type':'application/json'}))
        if r.get('errors'):raise RuntimeError(r['errors'])
        return r['data']['user']
    out={}
    for y in q(f'{{user(login:"{USER}"){{contributionsCollection{{contributionYears}}}}}}')['contributionsCollection']['contributionYears']:
        c=q(f'{{user(login:"{USER}"){{contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{contributionCalendar{{weeks{{contributionDays{{date contributionCount}}}}}}}}}}}}')
        for w in c['contributionsCollection']['contributionCalendar']['weeks']:
            for d in w['contributionDays']:out[d['date']]=d['contributionCount']
    return out
def _page(today):
    out={}
    for y in range(2020,today.year+1):
        h=_get(f'https://github.com/users/{USER}/contributions?from={y}-01-01&to={y}-12-31');ids={}
        for td in re.findall(r'<td[^>]*data-date[^>]*>',h):ids[re.search(r' id="([^"]+)"',td)[1]]=re.search(r'data-date="([^"]+)"',td)[1]
        for i,t in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*([^<]*)',h):
            m=re.match(r'([\d,]+) contribution',t)
            if i in ids:out[ids[i]]=int(m[1].replace(',','')) if m else 0
    if not any(out.values()):raise RuntimeError('no counts on the calendar page')
    return out
def load():
    today=datetime.now(timezone.utc).date();token=os.environ.get('GITHUB_TOKEN')
    for name,f in (('graphql',lambda:_graphql(token)) if token else ('graphql',None)),('page',lambda:_page(today)):
        if not f:continue
        try:
            d={k:v for k,v in f().items() if k<=today.isoformat()}
            if any(d.values()):print('contributions from',name);return summary(d,today)
        except Exception as e:print('contributions:',name,'failed:',e,file=sys.stderr)
    s=json.loads(SAVED.read_text());print('contributions from the saved copy of',s['date'],file=sys.stderr);return summary(s['days'],date.fromisoformat(s['date']))
def summary(d,today):
    on=sorted(date.fromisoformat(k) for k,v in d.items() if v);runs=[]
    for x in on:
        if runs and x-runs[-1][1]==timedelta(1):runs[-1][1]=x
        else:runs.append([x,x])
    n=lambda r:(r[1]-r[0]).days+1
    best=max(runs,key=lambda r:(n(r),r[1]));last=runs[-1];cur=last if today-last[1]<=timedelta(1) else None
    years={y:0 for y in range(on[0].year,today.year+1)}
    for k,v in d.items():
        if int(k[:4]) in years:years[int(k[:4])]+=v
    top=max(on,key=lambda x:(d[x.isoformat()],x))
    return dict(total=sum(d.values()),since=on[0],cur=n(cur) if cur else 0,cur_run=cur,best=n(best),best_run=best,years=years,top=(top,d[top.isoformat()]),today=today)
