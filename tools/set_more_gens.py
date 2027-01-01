"""Insert content/euler/more/gens.js (College Algebra, Statistics and Fundamentals
practice generators, arcade rounds and probability curves) into
apps/calcmaster/base.html after the Differential Equations block. Re-running
replaces the previous copy."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
base = root / 'apps/calcmaster/base.html'
js = (root / 'content/euler/more/gens.js').read_text()
s = base.read_text()
A, B, D = '/* @@MORE-GENS-START@@ */\n', '/* @@MORE-GENS-END@@ */\n', '/* @@DE-GENS-END@@ */\n'
block = A + js.rstrip() + '\n' + B
if A in s:
    s = s[:s.index(A)] + block + s[s.index(B) + len(B):]
else:
    i = s.index(D) + len(D)
    s = s[:i] + block + s[i:]
base.write_text(s)
print({c: len(re.findall(rf"^{c}\(", js, re.M)) for c in ('CA', 'IS', 'FM')})
