import tempfile,os,re,sys,os,subprocess,html
from html.parser import HTMLParser
L=sys.argv[1]
void={'br','hr','img','meta','link','input','path','rect','line','circle','polygon','polyline','ellipse','use','stop'}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in void: s.st.append(t)
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in void: return
        if s.st and s.st[-1]==t: s.st.pop()
        else: s.err.append((t,s.getpos()))
# Issue 56: the workflow checks the judged tree out beside the judge (judge/ and tree/), so a
# symbolic link at or under L, or a listed path with "..", could make this script judge
# another folder or open a file of the runner. A link fails the check and is neither opened
# nor walked into; no folder is skipped by name.
if os.path.islink(L) or not os.path.isdir(L):
    print('LINK or not a folder:',L); print('CHECK FAILED'); sys.exit(1)
bad=0
act=[]
links=[]
for d,ds,fs in os.walk(L):
    for n in ds+fs:
        if os.path.islink(os.path.join(d,n)): links.append(os.path.join(d,n)); print('LINK',os.path.join(d,n))
    for f in fs:
        p=os.path.join(d,f)
        if f.endswith('.html') and not os.path.islink(p):
            t=open(p).read(); x=P(); x.feed(t)
            if x.err or x.st: bad+=1; print('UNBALANCED',p,x.err[:3],x.st[:3])
            for m in re.findall(r'<script|\bon\w+\s*=|javascript:|<iframe|<form',t) if 'index.html' not in p else []: (print('ACTIVE',p,m), act.append(p))
print('html files with faults:',bad)
if links:
    print('CHECK FAILED'); sys.exit(1)
idx=open(L+'/index.html').read()
js=re.search(r'<script>(.*)</script>',idx,re.S).group(1)
open(os.path.join(tempfile.gettempdir(),'ara_idx.js'),'w').write(js.split('var cache')[0]+'\nconsole.log(JSON.stringify(LIBRARY.flatMap(g=>g.items.map(i=>i.src))));console.log(LIBRARY.map(g=>g.n+":"+g.title+(g.pending?" (pending)":"")).join("\\n"))')
out=subprocess.run(['node',os.path.join(tempfile.gettempdir(),'ara_idx.js')],capture_output=True,text=True); print(out.stdout[-900:],out.stderr[-300:])
import json
srcs=json.loads(out.stdout.split('\n')[0])
# A listed path counts as present only if it is relative, has no part "..", and names a
# regular file as it is listed (issue 56; no link can be in it, since a link fails above).
def present(s): return isinstance(s,str) and not s.startswith('/') and '..' not in s.split('/') and os.path.isfile(L+'/'+s)
missing=[s for s in srcs if not present(s)]
print('missing locally:',missing)
if bad or act or missing:
    print('CHECK FAILED'); sys.exit(1)
print('CHECK PASSED')
