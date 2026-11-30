import os,re,sys,json
from html.parser import HTMLParser
# The library's text is read as data and never run. The workflow runs this file
# from the default branch on text that a pull request supplies (pull_request_target),
# so nothing in that text may be executed: the index is parsed, not evaluated, and
# no symbolic link is followed. See .github/workflows/library-check.yml.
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
# One token of the index's LIBRARY literal: space, a comment, a JSON string, a number,
# a name, or one of [ ] { } , : ; Anything else is not data, and the check fails.
TOK=re.compile(r'\s+|/\*.*?\*/|//[^\n]*|"(?:[^"\\\n]|\\.)*"|-?\d+(?:\.\d+)?|[A-Za-z_$][\w$]*|[\[\]{},:;]',re.S)
def library(js):
    """Return the LIBRARY list of the index as data. It is parsed, never run."""
    m=re.search(r'\bvar\s+LIBRARY\s*=\s*',js)
    if not m: raise ValueError('no "var LIBRARY =" in the index script')
    toks=[]; i=m.end()
    while True:
        t=TOK.match(js,i)
        if not t: raise ValueError('not data at character %d: %r'%(i,js[i:i+40]))
        i=t.end(); s=t.group()
        if s.isspace() or s.startswith('/*') or s.startswith('//'): continue
        toks.append(s)
        if s==';': break
    if toks[-1]!=';' or toks[0]!='[': raise ValueError('LIBRARY is not one list literal ended by ";"')
    out=[]; depth=0
    for k,s in enumerate(toks[:-1]):
        if depth==0 and k>0: raise ValueError('more than one value before ";"')
        if s in '[{': depth+=1
        elif s in ']}': depth-=1
        if s in ('true','false','null') or s in '[]{},:' or s[0] in '"-0123456789': out.append(s)
        elif re.match(r'[A-Za-z_$]',s) and toks[k+1]==':': out.append('"%s"'%s)
        else: raise ValueError('not data: %r'%s)
    v=json.loads(''.join(out))
    if not (isinstance(v,list) and all(isinstance(g,dict) and isinstance(g.get('items'),list) and all(isinstance(x,dict) and isinstance(x.get('src'),str) for x in g['items']) for g in v)):
        raise ValueError('LIBRARY is not a list of groups, each with items that each have a src')
    return v
bad=0
act=[]
links=[]
for d,ds,fs in os.walk(L):
    if '.git' in d: continue
    for n in ds+fs:
        if os.path.islink(os.path.join(d,n)): print('LINK',os.path.join(d,n)); links.append(os.path.join(d,n))
    for f in fs:
        p=os.path.join(d,f)
        if os.path.islink(p): continue
        if f.endswith('.html'):
            t=open(p).read(); x=P(); x.feed(t)
            if x.err or x.st: bad+=1; print('UNBALANCED',p,x.err[:3],x.st[:3])
            for m in re.findall(r'<script|\bon\w+\s*=|javascript:|<iframe|<form',t) if 'index.html' not in p else []: (print('ACTIVE',p,m), act.append(p))
print('html files with faults:',bad)
srcs=None
try:
    if os.path.islink(L+'/index.html'): raise ValueError('index.html is a symbolic link')
    idx=open(L+'/index.html').read()
    js=re.search(r'<script>(.*)</script>',idx,re.S)
    if not js: raise ValueError('no <script> in the index')
    lib=library(js.group(1))
    srcs=[i['src'] for g in lib for i in g['items']]
    print('\n'.join('%s:%s%s'%(g.get('n'),g.get('title'),' (pending)' if g.get('pending') else '') for g in lib))
except (OSError,ValueError) as e:
    print('INDEX NOT READ:',e)
missing=[s for s in srcs if not os.path.exists(L+'/'+s)] if srcs is not None else None
print('missing locally:',missing)
if bad or act or links or missing or srcs is None:
    print('CHECK FAILED'); sys.exit(1)
print('CHECK PASSED')
