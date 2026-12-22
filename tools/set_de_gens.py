"""Insert content/euler/de/de_gens.js (Differential Equations practice generators
and arcade games) into apps/calcmaster/base.html, after the Calculus II generators.
Re-running replaces the previous copy (between the DE markers)."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
base = root / 'apps/calcmaster/base.html'
js = (root / 'content/euler/de/de_gens.js').read_text()
s = base.read_text()
A, B = '/* @@DE-GENS-START@@ */\n', '/* @@DE-GENS-END@@ */\n'
block = A + js.rstrip() + '\n' + B
if A in s:
    s = s[:s.index(A)] + block + s[s.index(B) + len(B):]
else:
    i = s.index("Q('c2', 13, 'c2PolarConic'")
    j = s.index('\n});\n', i) + len('\n});\n')
    s = s[:j] + '\n' + block + s[j:]
base.write_text(s)
print('DE generators:', len(re.findall(r"^Q\('de'", js, re.M)))
