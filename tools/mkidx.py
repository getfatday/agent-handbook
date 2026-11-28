"""Make the symptom index (two forms) from the manuals. Usage: mkidx.py LIB OUTDIR
Reads LIB/sessions/sN/manual.html and LIB/front/symptoms.html (for the hand-written Kernel column).
Writes OUTDIR/symptoms.html and OUTDIR/SYMPTOMS.md. Changes nothing in LIB."""
import re, html, sys, os
LIB, OUT = sys.argv[1], sys.argv[2]
ISSUE, DATE = "3", "2026-11-28"
FAULT = {1: 9, 2: 14, 3: 10, 4: 13, 5: 15, 6: 16, 7: 12, 8: 14, 9: 15, 10: 15, 11: 13, 12: 13}
REG = {1: (7, "Rule register"), 2: (13, "Coordination register"), 3: (9, "Party register"),
       4: (12, "Solution register"), 5: (14, "Evidence register"), 6: (15, "Improvement register"),
       7: (11, "Oversight register"), 8: (13, "Working context register"), 9: (14, "Verifiable work register"),
       10: (14, "Tool register"), 11: (12, "Records register"), 12: (12, "Trust register")}
P20 = "20 EARN, BOUND AND CLOSE"
NEW_KERNEL = {  # hand-written cells for the rows of ARA-012
    "EACH OUTSIDE ACTION WAITS": P20, "NO WORK AT NIGHT": P20, "APPROVERS WITH ONE VIEW": "",
    "LOSS WITH NO UPPER VALUE": "11 LIMIT WHAT A SESSION CAN DO", "FAULT RAN FOR HOURS": "",
    "RETURN FAILED": P20, "PUT BACK, AND NOT CLOSED": P20, "NOT VALID TOO LATE": P20,
    "CORRECTION DID NOT HOLD": "", "BOUND MOVES": P20, "ALLOWANCE USED, WORK CONTINUES": P20,
    "CLEAN RECORD, LARGE FAULT": "17 THE CONSEQUENCE SETS THE LINE", "GRANT NEVER RISES": P20,
    "WORKERS ABOVE THE OWNER": "11 LIMIT WHAT A SESSION CAN DO", "GRANT OF A DIFFERENT CLASS": P20,
    "JUDGE AGREES WITH ALL": "4 THE WORKER CANNOT REACH THE CHECK", "ACTIONS WITH NO OBSERVATION": "",
    "SHADOW GOOD, REAL USE BAD": "", "STOP CANNOT BE USED": "",
    "OTHER SIDE AS AUTHORITY": "10 DATA IS NOT INSTRUCTION", "THIRD PARTY PAID": P20,
    "GRANT METHOD ON ALL ACTIONS": "1 TEST FIRST",
}

def plain(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", " ", s).strip()

def section(n, k):
    t = open(f"{LIB}/sessions/s{n}/manual.html").read()
    m = re.search(r'<section id="s%d">(.*?)</section>' % k, t, re.S)
    assert m, (n, k)
    return m.group(1)

def fault_rows(n):
    s = section(n, FAULT[n])
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", s, re.S):
        tds = re.findall(r"<td>(.*?)</td>", tr, re.S)
        if len(tds) >= 2:
            rows.append((plain(tds[0]), plain(tds[1])))
    return rows

def reg_rules(n):
    s = section(n, REG[n][0])
    out = []
    for ol in re.findall(r"<ol[^>]*>(.*?)</ol>", s, re.S):
        out += [plain(li) for li in re.findall(r"<li>(.*?)</li>", ol, re.S)]
    return out

# the hand-written column of the existing page, by manual and symptom
old = open(f"{LIB}/front/symptoms.html").read()
oldk = {}
for blk in re.findall(r'<h3><a href="#s(\d+)-manual">.*?Fault isolation\..*?</h3>(.*?)</table>', old, re.S):
    n = int(blk[0])
    for tr in re.findall(r"<tr>(.*?)</tr>", blk[1], re.S):
        tds = re.findall(r"<td>(.*?)</td>", tr, re.S)
        if len(tds) == 3:
            oldk[(n, plain(tds[0]))] = plain(tds[2])

faults = {n: fault_rows(n) for n in FAULT}
rules = {n: reg_rules(n) for n in REG}
nf = sum(len(v) for v in faults.values()); nr = sum(len(v) for v in rules.values())
missing = []
def kcell(n, sym):
    if n == 12:
        if sym not in NEW_KERNEL: missing.append((n, sym)); return ""
        return NEW_KERNEL[sym]
    if (n, sym) not in oldk: missing.append((n, sym)); return ""
    return oldk[(n, sym)]

intro = [
    "This page is an index. A program made it from the twelve manuals, and it can be made again (%s Section 7). It holds no rule and no term. Each row is the text of a manual, word for word. If a row and its manual differ, the manual is correct and this page is made again.",
    "It loads on demand. Use it for a fault that no sign of the kernel names. Find the symptom. Then open the section of the manual: the row there gives the action.",
    "Section 1 has the %d rows of the twelve \"Fault isolation\" sections. Section 2 has the %d rules below the twelve registers. The column \"Kernel\" in Section 1 is not a part of the copied rows. The session that made the kernel wrote it by hand: it names the principle of the kernel that the row is nearest to, by the judgment of that session. For the rows of ARA-012, the session that made that manual wrote it. No second party examined each cell. An empty cell means that no principle is near." % (nf, nr),
]
e = html.escape
def A(n): return '<a href="#s%d-manual">ARA-%03d</a>' % (n, n)

H = ['<article class="doc">', '', '<header class="sheet">', '  <h1>Symptom index</h1>',
     '  <div class="meta"><span>DOC ARA-000-S</span><span>ISSUE %s</span><span>%s</span><span>VENDOR-NEUTRAL</span></div>' % (ISSUE, DATE),
     '</header>', '', '<section id="s0">',
     '  <p>' + e(intro[0], quote=False) % A(5) + '</p>', '  <p>' + e(intro[1], quote=False) + '</p>',
     '  <p>' + e(intro[2], quote=False) + '</p>', '</section>', '<section id="s1">',
     '  <h2><span class="n">1</span>Fault rows</h2>']
M = ['# Symptom index', '', 'DOC ARA-000-S · ISSUE %s · %s · VENDOR-NEUTRAL' % (ISSUE, DATE), '',
     intro[0] % 'ARA-005', '', intro[1], '', intro[2], '', '## 1. Fault rows', '']
def md(s): return s.replace("|", "\\|")
for n in sorted(faults):
    rows = faults[n]
    H += ['  <h3>%s Section %d, Fault isolation. %d rows.</h3>' % (A(n), FAULT[n], len(rows)), '  <div class="scroll">',
          '    <table class="wide txt">', '      <thead><tr><th>Symptom</th><th>Probable cause</th><th>Kernel</th></tr></thead>', '      <tbody>']
    M += ['### ARA-%03d Section %d, Fault isolation. %d rows.' % (n, FAULT[n], len(rows)), '',
          '| Symptom | Probable cause | Kernel |', '|---|---|---|']
    for sym, cause in rows:
        k = kcell(n, sym)
        H.append('        <tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (e(sym, quote=False), e(cause, quote=False), e(k, quote=False)))
        M.append('| %s | %s | %s |' % (md(sym), md(cause), md(k)))
    H += ['      </tbody>', '    </table>', '  </div>']; M.append('')
H += ['</section>', '<section id="s2">', '  <h2><span class="n">2</span>Rules below the registers</h2>']
M += ['## 2. Rules below the registers', '']
for n in sorted(rules):
    rs = rules[n]
    H += ['  <h3>%s Section %d, %s. %d rules.</h3>' % (A(n), REG[n][0], REG[n][1], len(rs)), '  <div class="scroll">',
          '    <table class="wide txt">', '      <thead><tr><th>Rule</th><th>Text</th></tr></thead>', '      <tbody>']
    M += ['### ARA-%03d Section %d, %s. %d rules.' % (n, REG[n][0], REG[n][1], len(rs)), '', '| Rule | Text |', '|---|---|']
    for i, r in enumerate(rs, 1):
        H.append('        <tr><td>%d</td><td>%s</td></tr>' % (i, e(r, quote=False)))
        M.append('| %d | %s |' % (i, md(r)))
    H += ['      </tbody>', '    </table>', '  </div>']; M.append('')
H += ['</section>', '<p class="xref">How this page is made: <a href="#k1-sources">Appendix K</a>, A7. The <a href="#kernel">kernel</a>: Section 4 has the signs.</p>', '</article>', '']
M += ['How this page is made: Appendix K, A7. The kernel: Section 4 has the signs.', '']
os.makedirs(OUT, exist_ok=True)
open(OUT + "/symptoms.html", "w").write("\n".join(H))
open(OUT + "/SYMPTOMS.md", "w").write("\n".join(M))
print("fault rows", nf, {n: len(v) for n, v in faults.items()})
print("register rules", nr, {n: len(v) for n, v in rules.items()})
print("rows with no kernel cell found:", missing)
