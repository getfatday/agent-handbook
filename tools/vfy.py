"""Verify: each row of the symptom index is word for word in its manual; the two forms agree; the two kernel forms agree."""
import re,html,sys
L=sys.argv[1]
def plain(s): return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",s))).strip()
man={n:plain(open(f"{L}/sessions/s{n}/manual.html").read()) for n in range(1,13)}
t=open(L+"/front/symptoms.html").read()
bad=0;nf=nr=0
for n,kind,body in re.findall(r'<h3><a href="#s(\d+)-manual">.*?</a> Section \d+, (.*?)\. \d+ \w+\.</h3>(.*?)</table>',t,re.S):
    n=int(n)
    for tr in re.findall(r"<tr>(.*?)</tr>",body,re.S):
        tds=[plain(x) for x in re.findall(r"<td>(.*?)</td>",tr,re.S)]
        if not tds: continue
        if kind=="Fault isolation":
            nf+=1; cells=tds[:2]
        else:
            nr+=1; cells=tds[1:2]
        for c in cells:
            if c not in man[n]: bad+=1; print("NOT IN MANUAL",n,c[:80])
print("fault rows",nf,"register rules",nr,"cells not found",bad)
# two forms of the index
def words(s): return re.findall(r"[A-Za-z0-9][A-Za-z0-9,\-'\.%]*",s)
h=plain(t); m=open(L+"/front/SYMPTOMS.md").read()
m2=re.sub(r"\\\|","|",m); m2=re.sub(r"^\|[-|]+\|$","",m2,flags=re.M); m2=re.sub(r"[#|·]"," ",m2)
h2=re.sub(r"[|·]"," ",h)
wa,wb=words(h2),words(m2)
print("index forms: words",len(wa),len(wb),"same" if wa==wb else "DIFFER")
if wa!=wb:
    for i,(x,y) in enumerate(zip(wa,wb)):
        if x!=y: print(i,wa[i-5:i+8],wb[i-5:i+8]); break
k=plain(open(L+"/front/kernel.html").read()); km=open(L+"/front/KERNEL.md").read()
km2=re.sub(r"[#\[\]·]"," ",km); km2=re.sub(r"^\s*(\d+\.|-)\s","",km2,flags=re.M)
ka=words(re.sub(r"[\[\]·]"," ",k)); kb=words(km2)
print("kernel forms: words",len(ka),len(kb))
import difflib
d=[x for x in difflib.unified_diff(ka,kb,lineterm="",n=3)]
print("\n".join(d[:80]))
