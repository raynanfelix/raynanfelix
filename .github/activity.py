from pathlib import Path
import re,datetime,urllib.request
data=urllib.request.urlopen("https://github.com/users/raynanfelix/contributions",timeout=30).read().decode()
counts=dict(re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>(No|[0-9,]+) contributions? on',data))
days=sorted(re.findall(r'data-date="([\d-]+)"[^>]*id="(contribution-day-component-\d+-\d+)"[^>]*data-level="(\d)"',data))
assert len(days)>=360 and all(k in counts for d,k,l in days)
nums=[int(counts[k].replace("No","0").replace(",","")) for d,k,l in days]
best=cur=0
for n in nums:
 cur=cur+1 if n else 0
 best=max(best,cur)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 324" width="1100" height="324"><rect width="1100" height="324" rx="18" fill="#17132c"/>']
def text(x,y,s,n,c='#f8efff'):
 svg.append(f'<text x="{x}" y="{y}" font-size="{n}" font-weight="600" fill="{c}" font-family="monospace">{s}</text>')
for i,(v,label) in enumerate([(sum(nums),'CONTRIBUTIONS'),(sum(n>0 for n in nums),'ACTIVE DAYS'),(best,'LONGEST STREAK'),(max(nums),'BEST DAY')]):
 x=45+i*265;text(x,50,v,32);text(x,76,label,16,'#c7aaff')
for i,(d,k,l) in enumerate(days):
 _,_,_,row,col=k.split('-')
 x=45+int(col)*19;y=125+int(row)*19
 date=datetime.date.fromisoformat(d)
 if date.day<=7 and row=='0' and int(col)<51:text(x,113,date.strftime('%b'),14,'#ccbcdf')
 color=['#33294d','#6545a2','#9865dc','#dd93ff','#ffcecc'][int(l)]
 svg.append(f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="{color}"><title>{d} · {nums[i]}</title></rect>')
text(45,295,days[0][0]+'  →  '+days[-1][0],16,'#d1c3ec')
text(825,295,'GITHUB  /  ACTIVITY',16,'#d1c3ec')
svg.append('</svg>')
Path('activity.svg').write_text('\n'.join(svg),encoding='utf8')
print(sum(nums),best,days[-1])
