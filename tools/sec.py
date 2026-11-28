import re,sys,html
t=open(sys.argv[1]).read()
t=re.sub(r'<svg.*?</svg>','',t,flags=re.S)
t=re.sub(r'<li>','\n- ',t); t=re.sub(r'</(p|h2|h3|tr|dt|dd|div|figcaption)>','\n',t); t=re.sub(r'</t[dh]>',' | ',t)
t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\n\s*\n+','\n',t)
for pat in sys.argv[2:]:
    for m in re.finditer(pat,t):
        s=max(0,m.start()-int(700)); print('>>>',pat); print(t[s:m.end()+900]); print('-----')
        break
