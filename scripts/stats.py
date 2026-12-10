import json,os,re,urllib.request,datetime as dt
def gql(q):
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    return json.load(urllib.request.urlopen(r))['data']['user']
def fetch():
    u=gql('{user(login:"Codsach"){repositories(privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){totalCount}contributionsCollection{contributionYears}}}')
    days={};total=0;today=dt.datetime.now(dt.timezone.utc).date().isoformat()
    for y in u['contributionsCollection']['contributionYears']:
        c=gql(f'{{user(login:"Codsach"){{contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{contributionCalendar{{totalContributions weeks{{contributionDays{{date contributionCount}}}}}}}}}}}}')['contributionsCollection']['contributionCalendar']
        total+=c['totalContributions']
        for w in c['weeks']:
            for d in w['contributionDays']:
                if d['date']<=today: days[d['date']]=d['contributionCount']
    run=best=0;seq=[days[k] for k in sorted(days)]
    for n in seq:
        run=run+1 if n else 0;best=max(best,run)
    cur=0
    if seq and not seq[-1]: seq.pop()
    while seq and seq.pop(): cur+=1
    return [f'{total:,}',str(cur),str(best),str(u['repositories']['totalCount'])]
vals=fetch() if os.getenv('GITHUB_TOKEN') else ['–']*4
font=''.join(re.findall(r'@font-face\{[^}]*\}',open('assets/intro.svg').read()))
labels=['total contributions','current streak (days)','longest streak (days)','public repositories']
for sfx,W,cols in (('',880,4),('-m',420,2)):
    H=12+28+(4//cols)*80
    o=''
    for i,(v,l) in enumerate(zip(vals,labels)):
        x=6+(W-12)/cols*(i%cols+.5);y=62+80*(i//cols)
        o+=f'<text x="{x}" y="{y}" font-size="34" font-weight="700" fill="#ff6b35">{v}</text><text x="{x}" y="{y+26}" font-size="14" fill="#9a9fab">{l}</text>'
    open(f'assets/stats{sfx}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="S,sans-serif" text-anchor="middle"><style>{font}</style><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#1b1e25"/><stop offset="1" stop-color="#13151a"/></linearGradient></defs><rect x="6" y="6" width="{W-12}" height="{H-12}" rx="18" fill="url(#s)" stroke="#fff" stroke-opacity=".08"/>{o}</svg>')
