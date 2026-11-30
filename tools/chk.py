import os,re,sys,json
from html.parser import HTMLParser
# The library's text is read as data and never run. The workflow runs this file
# from the default branch on text that a pull request supplies (pull_request_target),
# so nothing in that text may be executed: the index is parsed, not evaluated. A
# symbolic link is never opened or walked into: the folder given, any entry under it
# and any path the index lists fail the check if they are a link, and every listed
# path must stay inside the folder. See .github/workflows/library-check.yml.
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
# Each token must mean the same here as in JavaScript, so that the list read from the
# script's text up to "var cache" is the list node reads from that text, or the check
# fails. The text after "var cache" is not read token by token (see library() below).
# With re.ASCII, space is only the six characters
# " \t\n\r\f\v", each of which JavaScript also takes as space or a line end; any
# other character that JavaScript or Python counts as space (U+001C to U+001F, U+0085,
# U+00A0, U+2028, U+2029, ...) fails the check where it stands between tokens. A line
# comment ends at every line end that JavaScript knows: \n, \r, U+2028 and U+2029, so
# the text after it is read as JavaScript reads it. Names and numbers are ASCII only.
TOK=re.compile(r'\s+|/\*.*?\*/|//[^\n\r\u2028\u2029]*|"(?:[^"\\\n]|\\.)*"|-?\d+(?:\.\d+)?|[A-Za-z_$][\w$]*|[\[\]{},:;]',re.S|re.ASCII)
def library(js):
    """Return the LIBRARY list of the index as data. It is parsed, never run."""
    # The script's first statement, after space and comments only, must be
    # "var LIBRARY = [...];". The text before it is read with the same tokens, so a
    # "var LIBRARY =" inside a comment is skipped as a comment, not taken as the list.
    i=0; head=[]
    while len(head)<2:
        t=TOK.match(js,i)
        if not t: raise ValueError('not data at character %d: %r'%(i,js[i:i+40]))
        i=t.end(); s=t.group()
        if s.isspace() or s.startswith('/*') or s.startswith('//'): continue
        head.append(s)
    eq=re.compile(r'[ \t\r\n]*=[ \t\r\n]*').match(js,i)
    if head!=['var','LIBRARY'] or not eq: raise ValueError('the index script does not open with "var LIBRARY =": %r'%head)
    i=eq.end()
    toks=[]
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
    # The next statement, after space and comments only, must be "var cache": main's
    # copy of this script (up to 1a75edd) ran the text before "var cache" in node, so
    # nothing that it ran beyond the list may stand there unread here.
    j=i; nxt=[]
    while len(nxt)<2:
        t=TOK.match(js,j)
        if not t: break
        j=t.end(); s=t.group()
        if s.isspace() or s.startswith('/*') or s.startswith('//'): continue
        nxt.append(s)
    if nxt!=['var','cache']: raise ValueError('the list is not followed by "var cache": %r'%nxt)
    # After the list, the name may only be read by LIBRARY.forEach( ; any other use
    # (another declaration, an assignment, a change to the list) fails the check. The
    # text after "var cache" is only searched for the text LIBRARY: it is not read token
    # by token, so a character between its tokens is not looked at, and code there that
    # lists a file without naming LIBRARY, or a syntax error that stops a browser from
    # running the page, is not seen; main's script did not read that text either.
    for u in re.finditer(r'LIBRARY',js[i:]):
        if not js[i+u.start():].startswith('LIBRARY.forEach('): raise ValueError('LIBRARY used after its list other than by LIBRARY.forEach(: %r'%js[i+u.start()-20:i+u.start()+40])
    # The tokens are joined with a space, so that JSON's grammar applies to the same
    # tokens JavaScript sees: "1 5" stays two numbers, which json.loads refuses, and is
    # never read as 15. A key given twice in one object, or the key __proto__ (which in
    # JavaScript sets the prototype and is not a property, and may not be given twice),
    # is refused, so that every object read has the properties JavaScript gives it.
    def obj(pairs):
        d={}
        for k,x in pairs:
            if k=='__proto__': raise ValueError('the key __proto__ in the list')
            if k in d: raise ValueError('the key %r given twice in one object'%k)
            d[k]=x
        return d
    v=json.loads(' '.join(out),object_pairs_hook=obj)
    if not (isinstance(v,list) and all(isinstance(g,dict) and isinstance(g.get('items'),list) and all(isinstance(x,dict) and isinstance(x.get('src'),str) for x in g['items']) for g in v)):
        raise ValueError('LIBRARY is not a list of groups, each with items that each have a src')
    return v
def nolink(rel):
    """True if no part of L/rel, from L down, is a symbolic link. Each part is tested
    with lstat before the next is looked at, so no link is resolved."""
    q=L
    if os.path.islink(q): return False
    for part in rel.split('/'):
        q=os.path.join(q,part)
        if os.path.islink(q): return False
    return True
bad=0
act=[]
links=[]
walkerr=[]
top=os.path.islink(L) or not os.path.isdir(L)
if os.path.islink(L): print('LINK',L); links.append(L)
elif top: print('NOT A FOLDER',L); walkerr.append(L)
for d,ds,fs in (os.walk(L,onerror=lambda e:(print('NOT READ',e),walkerr.append(e))) if not top else []):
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
    if top: raise ValueError('the folder is not read')
    if os.path.islink(L+'/index.html'): raise ValueError('index.html is a symbolic link')
    idx=open(L+'/index.html').read()
    js=re.search(r'<script>(.*)</script>',idx,re.S)
    if not js: raise ValueError('no <script> in the index')
    lib=library(js.group(1))
    srcs=[i['src'] for g in lib for i in g['items']]
    print('\n'.join('%s:%s%s'%(g.get('n'),g.get('title'),' (pending)' if g.get('pending') else '') for g in lib))
except (OSError,ValueError) as e:
    print('INDEX NOT READ:',e)
def present(s):
    """A listed path is present if it is relative, has no part "..", has no symbolic
    link in it, and, as it is listed, names a regular file. The path as listed is the
    one tested, not a normalised form of it: "front/x.html/" or "front/x.html/." names
    no file (a page would ask for it as listed), so it counts as missing."""
    if not s or os.path.isabs(s) or '..' in s.split('/'): return False
    n=os.path.normpath(s)
    if n=='.': return False
    return nolink(n) and os.path.isfile(os.path.join(L,s))
missing=[s for s in srcs if not present(s)] if srcs is not None else None
print('missing locally:',missing)
if bad or act or links or walkerr or missing or srcs is None:
    print('CHECK FAILED'); sys.exit(1)
print('CHECK PASSED')
