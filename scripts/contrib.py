import json,os,urllib.request
def draw(weeks,title):
    for sfx,n,W in (('',53,880),('-m',26,420)):
        w=weeks[-n:];s=(W-56)/n;o=''
        for i,wk in enumerate(w):
            for d in wk['contributionDays']:
                c=d['contributionCount'];col='#20232b' if not c else '#6b3220' if c<3 else '#a3461f' if c<6 else '#d95a28' if c<10 else '#ff8a5c'
                o+=f'<rect x="{28+i*s:.1f}" y="{58+d["weekday"]*s:.1f}" width="{s-3:.1f}" height="{s-3:.1f}" rx="2" fill="{col}"/>'
        H=int(76+7*s)
        open(f'assets/contrib{sfx}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif"><rect x="6" y="6" width="{W-12}" height="{H-12}" rx="18" fill="#15171c" stroke="#262a33"/><text x="28" y="40" font-size="18" font-weight="700" fill="#f2efe8">{title}</text>{o}</svg>')
if os.getenv('GITHUB_TOKEN'):
    q='{user(login:"Codsach"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday}}}}}}'
    r=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
    cal=json.load(urllib.request.urlopen(r))['data']['user']['contributionsCollection']['contributionCalendar']
    draw(cal['weeks'],f"{cal['totalContributions']:,} contributions in the last year")
else:
    draw([{'contributionDays':[{'contributionCount':0,'weekday':d} for d in range(7)]}]*53,'Contributions: run the workflow to load')
