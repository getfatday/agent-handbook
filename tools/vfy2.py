import re,html,sys,difflib
L=sys.argv[1]
def toks(s): return re.findall(r"[A-Za-z][A-Za-z\-']*|\d[\d,]*",s)
def htxt(p):
    t=open(p).read()
    t=re.sub(r'<span class="n">.*?</span>',' ',t); t=re.sub(r'<thead>.*?</thead>',' ',t,flags=re.S)
    t=re.sub(r'<tr><td>(\d+)</td>',r'<tr><td>',t) if 'kernel' in p else t
    t=re.sub(r'<h3>(\d+) ',r'<h3>\1 ',t)
    return html.unescape(re.sub(r"<[^>]+>"," ",t))
def mtxt(p):
    t=open(p).read()
    t=re.sub(r"^\|[-|]+\|$"," ",t,flags=re.M); t=re.sub(r"^\| Symptom \| Probable cause \| Kernel \|$|^\| Rule \| Text \|$"," ",t,flags=re.M)
    t=re.sub(r"^## \d+\. ","## ",t,flags=re.M)
    if 'KERNEL' in p: t=re.sub(r"^\d+\. "," ",t,flags=re.M)
    return t.replace("\\|","|")
for a,b in [("front/kernel.html","front/KERNEL.md"),("front/symptoms.html","front/SYMPTOMS.md")]:
    x,y=toks(htxt(L+"/"+a)),toks(mtxt(L+"/"+b))
    d=list(difflib.unified_diff(x,y,lineterm="",n=2))
    print(a,len(x),len(y),"SAME" if x==y else "DIFFER"); print(" ".join(d[:120]))
