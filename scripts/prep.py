import pandas as pd, re, json, sys
df=pd.read_csv(sys.argv[1])
df['s']=pd.to_datetime(df['Start Access Date']);df['e']=pd.to_datetime(df['End Access Date'])
df=df[df.e>='2026-01-01'].copy()
def comp(c,name,reason):
    x=f"{c}".lower().strip()
    if 'jeerahnon' in x: return 'Huawei'
    if x=='0896686639': return 'Teo Hong Silom'
    if 'check onu' in x or x=='china': return 'ZTE'
    rules=[('zte','ZTE'),('skyworth','Skyworth'),('fiberhome','FiberHome'),('fbh','FiberHome'),('fbe','FiberHome'),('huawei','Huawei'),('zyxel','Zyxel'),('nokia','Nokia'),('ncom','NCOM'),('teohong','Teo Hong Silom'),('teo hong','Teo Hong Silom'),('ths','Teo Hong Silom'),('เตียวฮง','Teo Hong Silom'),('t3','T3'),('bbtec','BBTEC'),('tpp','TPP Solution'),('h3c','H3C'),('raisecom','Raisecom'),('เรซคอม','Raisecom'),('ericsson','Ericsson'),('plume','Plume'),('iftx','IFTX'),('bfw','BFW'),('true','True (internal)')]
    if x=='hw': return 'Huawei'
    if x=='aci': return 'ACI'
    for k,v in rules:
        if k in x: return v
    return c.strip()
alias={'jeerahnon athanumaiweerakun':'Jeerahnon Thanumaiweerakun','jeerahnon thannumaiweerakun':'Jeerahnon Thanumaiweerakun',
'peem':'Peem Khokhad','peem khokhand':'Peem Khokhad','สุมินตรา สงคะมัย':'Sumintra Songkhamai','สุมินตรา':'Sumintra Songkhamai',
'ศราวุฒิ แจ้งนิล':'Sarawut Jaengnin','ศราวุฒิ':'Sarawut Jaengnin','ศราวุฒิ แจ้นิล':'Sarawut Jaengnin','นนทวุฒิ บุญเพ็ชร':'Nontawut Boonphet',
'ธนภาค ตาคำ':'Thanaphak Thakham','thanapahak thakham':'Thanaphak Thakham','tanes pasungsatwong':'Tanes Padungsatwong',
'wan gfei':'Wang Fei','wang.fei':'Wang Fei','jimmu':'Jimmy','tseng tzu chaio':'Tseng Tzu Chiao','john zhoujinghao':'Zhou Jinghao','jinghao zhou':'Zhou Jinghao',
'zenghaiping':'Zeng Haiping','ธนัญกรณ์ ทองบ่อ':'Thanankorn Thongbor','ธนกร ทองบ่อ':'Thanankorn Thongbor','mr.rattasat puchu':'Rattasat Puchu','wangxuekun':'Wang Xuekun',
'pitsanu pho-groun':'Pitsanu Pho-Groum','kakanang somboon':'Kakanang Somboon','fiberhome-jack':'Jack','thanakorn tungamornsi':'Thanakorn Tungamornsiri','nipon':'Nipon','pitsanu pho-groum':'Pitsanu Pho-Groum','thanawut.s':'Thanawut Sintopwongsanon','maneerat':'Maneerat Muanchanphen','songwut.b':'Songwut Bunrut','tiprada.l':'Tiprada Leelathapawan','sirawish s':'Sirawish Sirisawat'}
def person(n):
    x=re.sub(r'[\u0e3a]','',str(n))
    x=re.sub(r'<[^>]*>','',x); x=re.sub(r'\(.*?\)','',x); x=re.sub(r'\bby\b.*$','',x,flags=re.I)
    x=re.sub(r'\s+',' ',x).strip().strip(',').strip()
    names=[p.strip() for p in x.split(',') if p.strip()]
    out=[]
    for p in names:
        k=p.lower()
        if k in alias: out.append(alias[k]); continue
        out.append(p if re.search(r'[ก-๙]',p) or '.' in p else ' '.join(w.capitalize() if not w.isupper() or len(w)>3 else w.capitalize() for w in p.split()))
    return out
CATS=[('acs',r'\bacs\b|incognito|tr-?069|tr-?369'),('chamber',r'tr-?398|long\w*vity|chamber|high tem'),
('power',r'batter|li50|li\.?\s?50|cabinet|\bbms\b|\bsoh\b|lithium|\bcab\b'),('voice',r'voice|voip'),('iot',r'camera|speaker|iot|light bulb|gen ?5'),
('wifi',r'wi-?fi|air ?[67]|t72|mesh|f6605|beacon|\bap\b'),('olt',r'\bolt\b|c6\d0|c300|gf-?16|g16|an6|an5121|mdu|df-?32|umc|zenic|edfa|efda|gfoa|hsca|patch|sfp|migration|alarm|autin|snmp|ip qam|tvs|iop|odn|service card|switch|cem|site survey|configuration tool'),
('onu',r'\bonu|\bont|\bcpe|modem|t62|selftest|self test|product|dongle|hg6145|firmware'),('poc',r'poc|training|ojt|lifemote|plume|demo|dashboard'),('meet',r'meet|kickoff|customer|present')]
def cat(r):
    x=str(r).lower()
    if re.search(r'\bojt\b',x): return 'poc'
    for k,p in CATS:
        if re.search(p,x): return k
    return 'other'
Y0=pd.Timestamp('2026-01-01');Y1=pd.Timestamp('2026-12-31')
rows=[]
for _,r in df.iterrows():
    ppl=person(r['Requestor']); s=max(r.s,Y0); e=min(r.e,Y1)
    rows.append({'p':ppl,'c':comp(r['Company'],r['Requestor'],r['Reason']),'s':r.s.strftime('%Y-%m-%d'),'e':r.e.strftime('%Y-%m-%d'),
      'st':{'Approved':'A','Pending':'P','Rejected':'R'}[r['Approval Status']],'ap':r['Approver'] if isinstance(r['Approver'],str) else '',
      'dc':r['Designated Contact'] if isinstance(r['Designated Contact'],str) else '','r':re.sub(r'\s+',' ',str(r['Reason'])).strip()[:180],'k':cat(r['Reason'])})
json.dump(rows,open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
d=pd.DataFrame(rows)
print(d.c.value_counts().to_string()); print(d.k.value_counts().to_string())
print(d[d.k=='other'].r.tolist())
from collections import Counter
print(Counter(p for l in d.p for p in l).most_common(45))
