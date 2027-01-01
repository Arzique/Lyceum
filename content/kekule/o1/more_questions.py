"""More Organic Chemistry I questions for the types that had only a few.

usage: python3 content/kekule/o1/more_questions.py      (needs rdkit)

Adds the questions below to the kb-ch<N> blocks of apps/chemmaster/base.html, with their drawings, and
updates the counts in kb-core. Questions already there (same text, choices and drawing) are left alone, so it is
safe to run again. Every product is checked: same skeleton rules, valid SMILES, four different choices."""
import hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'content', 'kekule', 'courses', 'o2'))
from mol import draw, canon
from rdkit import Chem
from rdkit.Chem import AllChem
P = os.path.join(ROOT, 'apps', 'chemmaster', 'base.html')
MOLS = {}
def M(smi, hi=None):
    c = canon(smi) if hi is None else smi
    k = 'm' + hashlib.md5(('o1' + c + str(hi)).encode()).hexdigest()[:8]
    svg, pts = draw(c, 210, 140) if hi is None else draw(c, 170, 110, bond=24)
    if hi is not None:
        x, y = pts[hi]
        svg = svg.replace('>', "><ellipse cx='%s' cy='%s' rx='10.3' ry='10.3' fill='#F49E0A8C'/>" % (x, y), 1)
    MOLS[k] = svg
    return k
OUT = {}
def add(t, q): OUT.setdefault(t, []).append(q)
def S(t):
    "CH3 -> CH<sub>3</sub>, O^- -> O<sup>−</sup>"
    t = re.sub(r'(?<=[A-Za-z)\]])(\d+)', r'<sub>\1</sub>', t)
    t = re.sub(r'\^(2?[+-])', lambda m: '<sup>%s</sup>' % m.group(1).replace('-', '−'), t)
    return t
def tx(t, s, c, e, h=None):
    q = {'s': s, 'c': c, 'e': e}
    if h: q['h'] = h
    assert len(set(c)) == len(c) == 4, c
    add(t, q)
def rx(t, s, sm, right, wrong, e):
    cs = [canon(x) for x in [right] + wrong]; assert len(set(cs)) == 4, (s, cs)
    add(t, {'s': s, 'c': [{'m': M(x)} for x in cs], 'e': e, 'm': [M(sm)]})

# ---- Ch 4, arrows
A = 'c4_arrow'
tx(A, S('In the first step of the S<sub>N</sub>1 reaction of (CH3)3CBr, how many curved arrows are drawn?'), ['1', '2', '3', '0'], S('Only the C–Br bond breaks: one arrow from that bond onto Br. The nucleophile comes in a later step.'))
tx(A, S('How many curved arrows show the S<sub>N</sub>2 reaction of HO^- with CH3Br?'), ['2', '1', '3', '4'], 'One from the oxygen lone pair to carbon, and one from the C–Br bond onto Br. They happen in the same step.')
tx(A, S('How many curved arrows show the E2 reaction of CH3O^- with an alkyl bromide?'), ['3', '2', '1', '4'], 'Base to H, the C–H bond to form the C=C, and the C–Br bond onto Br.')
tx(A, 'When HBr adds to an alkene, the first curved arrow starts at:', ['the C=C π bond and points to H', 'the H of HBr and points to carbon', 'the H–Br bond and points to carbon', 'Br and points to carbon'], 'The π bond is the electron source (nucleophile) and the H of HBr accepts it. A second arrow puts the H–Br pair on Br.')
tx(A, 'A student draws an arrow from H<sup>+</sup> to the lone pair of an amine. What is wrong?', ['The arrow is backwards: it must start at the lone pair', 'Nothing is wrong', 'It should be a fishhook arrow', 'Amines never accept protons'], 'H<sup>+</sup> has no electrons to give. Arrows follow electrons, not atoms.')
tx(A, 'Which arrow would break the octet rule on carbon?', ['a lone pair attacking a CH<sub>4</sub> carbon with no bond breaking', 'a lone pair attacking a carbocation', 'a π bond moving onto O of a C=O', 'a C–Br bond moving onto Br'], 'Carbon with four bonds can only take a new bond if another one breaks at the same time.')
tx(A, 'An arrow goes from a lone pair on O<sup>−</sup> into the space between that O and the next C. What does it make?', ['a new π bond between O and C', 'a new lone pair on C', 'a positive charge on C', 'a broken O–C σ bond'], 'Lone pair to bond makes a π bond. If C already has an octet, another arrow must move a bond off it.')
tx(A, 'Which arrow move is never allowed when drawing resonance structures?', ['breaking a σ bond', 'moving a π bond to make a lone pair', 'moving a lone pair to make a π bond', 'moving a π bond next to a carbocation'], 'Resonance only moves π electrons and lone pairs. The σ framework and every atom stay put.')
tx(A, 'How many electrons does a carbocation’s carbon gain when a lone pair attacks it?', ['2 (a full octet results)', '1', '4', '8'], 'It has 6 valence electrons; the new bond brings it to 8.')
tx(A, 'In a 1,2-hydride shift, the curved arrow starts at:', ['the C–H bond next to the carbocation', 'the carbocation', 'the H nucleus alone', 'a lone pair on the leaving group'], 'H moves with its two bonding electrons, so the arrow starts at the bond and points to the empty orbital.')
tx(A, S('Which pair is listed as (nucleophile, electrophile)?'), [S('(NH3, CH3I)'), S('(CH3I, NH3)'), S('(H^+, H2O)'), S('(BH3, NH3)')], 'NH<sub>3</sub> gives its lone pair to the δ+ carbon of CH<sub>3</sub>I. In the other pairs the electron-poor partner is listed first.')
# ---- Ch 5, nucleophiles
N = 'c5_nuc'; W = 'Which is the strongest nucleophile in methanol (polar protic)?'; D = 'Which is the strongest nucleophile in DMSO (polar aprotic)?'
def nu(w, c, e): tx(N, w, [S(x) for x in c], S(e))
nu(W, ['HS^-', 'HO^-', 'H2S', 'H2O'], 'Down a group wins in protic solvent: S is larger, more polarizable and less tightly solvated than O. Charged beats neutral.')
nu(W, ['N3^-', 'NO3^-', 'H2O', 'CH3OH'], 'Azide is a strong nucleophile. Nitrate is a very weak base with its charge spread over three oxygens.')
nu(W, ['C6H5S^-', 'C6H5O^-', 'C6H5SH', 'C6H5OH'], 'Same pattern as the halides in methanol: S beats O, and the anion beats its neutral acid.')
nu(W, ['NH2NH2', 'H2O', 'CH3OH', 'CH3COOH'], 'Nitrogen holds its lone pair less tightly than oxygen, so the amine is the best neutral nucleophile here.')
nu(W, ['HSe^-', 'HS^-', 'HO^-', 'H2O'], 'Selenium is below sulfur and oxygen: the largest and most polarizable donor wins in a protic solvent.')
nu(D, ['CH3O^-', 'CH3COO^-', 'CH3OH', 'CH3COOH'], 'Without hydrogen bonding, nucleophilicity follows basicity. Acetate’s charge is spread over two oxygens, so it is weaker than methoxide.')
nu(D, ['CH3CH2O^-', '(CH3)3CO^-', 'C6H5O^-', 'CH3CH2OH'], 'tert-Butoxide is crowded and phenoxide is resonance stabilized, so small, localized ethoxide is best.')
nu(D, ['HO^-', 'F^-', 'H2O', 'HF'], 'Across a row nucleophilicity falls with electronegativity: O gives its electrons more easily than F.')
nu(D, ['Cl^-', 'Br^-', 'I^-', 'H2O'], 'In an aprotic solvent the order follows basicity, so Cl<sup>−</sup> is ahead of Br<sup>−</sup> and I<sup>−</sup> (the reverse of methanol).')
nu('Which base is the poorest nucleophile because of its size?', ['LDA, [(CH3)2CH]2N^-', 'CH3O^-', 'HO^-', 'CN^-'], 'LDA is a very strong base, but two isopropyl groups keep its nitrogen away from carbon. It takes protons instead.')
nu('Which solvent makes NaF the best nucleophile for an S<sub>N</sub>2 reaction?', ['DMF', 'CH3OH', 'H2O', 'CH3CH2OH'], 'DMF dissolves the cation but cannot hydrogen bond to F<sup>−</sup>, which leaves the small anion free.')
# ---- Ch 6, dehydration
Y = 'c6_dehyd'; Ys = 'What is the major product when this alcohol is heated with concentrated H<sub>2</sub>SO<sub>4</sub>?'
Ph = 'c1ccccc1'
rx(Y, Ys, 'CC1(O)CCCCC1', 'CC1=CCCCC1', ['C=C1CCCCC1', 'CC1C=CCCC1', 'CC1CCC=CC1'], '3° alcohol, so E1. Losing an H from the ring gives the trisubstituted alkene; losing it from the CH<sub>3</sub> would give a disubstituted one.')
rx(Y, Ys, 'CCC(O)CC', 'C/C=C/CC', [r'C/C=C\CC', 'C=CCCC', 'CC(C)=CC'], 'Either neighbor gives pent-2-ene, and the trans isomer is the more stable one.')
rx(Y, Ys, 'CCC(C)(O)CC', 'CC=C(C)CC', ['C=C(CC)CC', 'C=CC(C)CC', 'CC(C)=CCC'], '3° alcohol, E1. Losing an H from a CH<sub>2</sub> gives the trisubstituted alkene (Zaitsev).')
rx(Y, Ys, 'CC(O)C' + Ph, 'C/C=C/' + Ph, ['C=CC' + Ph, r'C/C=C\%s' % Ph, 'C=C(C)' + Ph], 'The alkene forms in conjugation with the ring, and trans is more stable than cis.')
rx(Y, Ys, 'CC(O)C1CCC1', 'CC1=CCCC1', ['C=CC1CCC1', 'CC=C1CCC1', 'C=C1CCCC1'], 'The carbocation next to the strained four-membered ring expands it to a five-membered ring. A hydride shift and loss of H<sup>+</sup> give 1-methylcyclopentene.')
rx(Y, Ys, 'CC1CCC(O)CC1', 'CC1CCC=CC1', ['CC1=CCCCC1', 'C=C1CCCCC1', 'CC1C=CCCC1'], 'Both neighbors of the C–OH are the same, so only 4-methylcyclohexene forms directly.')
rx(Y, Ys, 'CC(C)(O)' + Ph, 'C=C(C)' + Ph, ['C/C=C/' + Ph, 'C=CC' + Ph, 'CC(C)' + Ph], 'The benzylic 3° carbocation forms easily. Every β-H is on a CH<sub>3</sub>, so there is only one alkene.')
rx(Y, Ys, 'CC(C)C(O)C(C)C', 'CC(C)=CC(C)C', ['C=C(C)CC(C)C', 'CC(C)=C(C)CC', 'C=CC(C)(C)C'], 'Losing the H on a neighboring CH gives the trisubstituted alkene.')
rx(Y, Ys, 'OC1CCCCC1' + Ph, 'C1(c2ccccc2)=CCCCC1', ['C1(c2ccccc2)C=CCCC1', 'C1(c2ccccc2)CCC=CC1', 'C(=C1CCCCC1)' + Ph], 'The more substituted alkene is also conjugated with the ring.')
# ---- Ch 6, E2 in rings
def cis(smi):
    m = Chem.AddHs(Chem.MolFromSmiles(smi)); AllChem.EmbedMolecule(m, 7); X = m.GetConformer().GetPositions()
    ring = list(m.GetRingInfo().AtomRings()[0]); import numpy as np
    c = X[ring].mean(0); n = np.linalg.svd(X[ring] - c)[2][2]; side = []
    for i in ring:
        ex = [b.GetIdx() for b in m.GetAtomWithIdx(i).GetNeighbors() if b.GetIdx() not in ring and b.GetAtomicNum() > 1]
        if ex: side.append(np.dot(X[ex[0]] - X[i], n) > 0)
    return side[0] == side[1]
Z = 'c6_anti'
for X_, xn in (('Br', 'bromo'), ('Cl', 'chloro')):
    for R, rn, base, bn in (('CC', 'ethyl', 'NaOCH<sub>2</sub>CH<sub>3</sub>', 'ethanol'), ('C', 'methyl', 'NaOCH<sub>3</sub>', 'methanol'), (Ph, 'phenyl', 'NaOCH<sub>2</sub>CH<sub>3</sub>', 'ethanol')):
        if (xn, rn) == ('bromo', 'methyl'): continue
        for a in ('@', '@@'):
            smi = '%s[C@H]1CCCC[C%sH]1%s' % (X_, a, R) if R != Ph else '%s[C@H]1CCCC[C%sH]1c1ccccc1'.replace('c1ccccc1', 'c2ccccc2') % (X_, a)
            k = 'cis' if cis(smi) else 'trans'
            f = lambda s: s.replace('R', R if R != Ph else 'c2ccccc2')
            one, three, four = f('C1(R)=CCCCC1'), f('C1(R)C=CCCC1'), f('C1(R)CCC=CC1')
            sub = f('CCOC1CCCCC1R') if 'CH<sub>2</sub>' in base else f('COC1CCCCC1R')
            nm = '%s-1-%s-2-%scyclohexane' % (k, xn, rn)
            if k == 'cis': e = 'E2 needs H and %s anti (both axial). When %s is axial the %s group is equatorial, so the H on C2 is axial and can leave: the more substituted alkene forms.' % (X_, X_, rn); ch = [one, [three, four, sub]]
            else: e = 'When %s is axial in the trans isomer, the %s group is axial too, so the C2 H is equatorial and cannot react. Only the H on C6 is anti, which gives the less substituted alkene.' % (X_, rn); ch = [three, [one, four, sub]]
            rx(Z, 'What is the major E2 product when %s is treated with %s in %s?' % (nm, base, bn), smi, ch[0], ch[1], e)
tx(Z, 'Which reacts faster in an E2 reaction with NaOCH<sub>2</sub>CH<sub>3</sub>?', ['cis-1-bromo-4-tert-butylcyclohexane', 'trans-1-bromo-4-tert-butylcyclohexane', 'They react at the same rate', 'Neither can react by E2'], 'The tert-butyl group stays equatorial. In the cis isomer that puts Br axial, ready for anti elimination; in the trans isomer Br is stuck equatorial.')
tx(Z, 'In a cyclohexane chair, the leaving group and the β-H must be:', ['both axial, one up and one down', 'both equatorial', 'both axial and both up', 'one axial and one equatorial'], 'Only neighboring axial bonds on opposite faces are 180° apart (anti-periplanar).')
tx(Z, 'In the reactive chair of trans-1-chloro-2-methylcyclohexane, the CH<sub>3</sub> group is:', ['axial', 'equatorial', 'replaced by an ethoxy group', 'either one, it makes no difference'], 'Trans-1,2 groups are both axial or both equatorial. E2 needs Cl axial, so CH<sub>3</sub> is axial as well, which also makes the reaction slow.')
# ---- Ch 7, rearrangements
R_ = 'c7_rearr'; Rs = 'What is the major product of this alkene with %s?'
rx(R_, Rs % 'HBr', 'CC(C)(C)C=C', 'CC(C)C(C)(C)Br', ['CC(Br)C(C)(C)C', 'BrCCC(C)(C)C', 'CC(C)C(C)CBr'], 'H<sup>+</sup> adds to the end carbon, a methyl shift turns the 2° carbocation into a 3° one, then Br<sup>−</sup> adds.')
rx(R_, Rs % 'H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>', 'CC(C)(C)C=C', 'CC(C)C(C)(C)O', ['CC(O)C(C)(C)C', 'OCCC(C)(C)C', 'CC(C)C(C)CO'], 'Acid-catalyzed hydration goes through a free carbocation, so the methyl shift happens before water adds.')
rx(R_, Rs % 'HCl', 'CC(C)C=C', 'CCC(C)(C)Cl', ['CC(Cl)C(C)C', 'ClCCC(C)C', 'CCC(C)CCl'], 'A hydride shift makes the 3° carbocation. Some unrearranged chloride forms too, but the 3° product is the major one.')
rx(R_, Rs % 'HCl', 'C=CC1CCCCC1', 'CCC1(Cl)CCCCC1', ['CC(Cl)C1CCCCC1', 'ClCCC1CCCCC1', 'CCC1CCCCC1Cl'], 'The H on the ring carbon shifts over, which puts the charge on a 3° ring carbon.')
rx(R_, Rs % 'HBr', 'C=CC1CCC1', 'CC1(Br)CCCC1', ['CC(Br)C1CCC1', 'CC1CCCC1Br', 'BrCCC1CCC1'], 'The carbocation beside the four-membered ring expands it to a five-membered ring (less strain). A hydride shift then gives the 3° carbocation.')
rx(R_, Rs % 'HBr', 'C=CC' + Ph, 'CCC(Br)' + Ph, ['CC(Br)C' + Ph, 'BrCCC' + Ph, 'CC(C)(Br)' + Ph], 'The 2° carbocation takes a hydride from the next carbon to become a resonance-stabilized benzylic carbocation.')
rx(R_, Rs % '1. Hg(OAc)<sub>2</sub>, H<sub>2</sub>O; 2. NaBH<sub>4</sub>', 'CC(C)C=C', 'CC(O)C(C)C', ['CCC(C)(C)O', 'OCCC(C)C', 'CCC(C)CO'], 'The bridged mercurinium ion does not rearrange, so OH stays on the Markovnikov carbon.')
rx(R_, Rs % '1. BH<sub>3</sub>·THF; 2. H<sub>2</sub>O<sub>2</sub>, NaOH', 'CC(C)(C)C=C', 'OCCC(C)(C)C', ['CC(O)C(C)(C)C', 'CC(C)C(C)(C)O', 'OCC(O)C(C)(C)C'], 'Hydroboration is one concerted step with no carbocation, so nothing shifts: anti-Markovnikov OH.')
rx(R_, Rs % '1. Hg(OAc)<sub>2</sub>, H<sub>2</sub>O; 2. NaBH<sub>4</sub>', 'C=CC1CCCCC1', 'CC(O)C1CCCCC1', ['CCC1(O)CCCCC1', 'OCCC1CCCCC1', 'CCC1CCCCC1O'], 'No free carbocation, so no hydride shift: the OH ends up on the carbon next to the ring.')
tx(R_, 'Which of these additions can rearrange the carbon skeleton?', ['HCl', 'Br<sub>2</sub>', 'BH<sub>3</sub>, then H<sub>2</sub>O<sub>2</sub>/NaOH', 'OsO<sub>4</sub>'], 'Only HCl makes a free carbocation. Br<sub>2</sub> goes through a bromonium ion, and the other two add in one step.')
tx(R_, 'A carbocation shift happens when it:', ['makes a more stable carbocation', 'makes a less substituted carbon', 'moves the charge next to the leaving group', 'always happens, for any carbocation'], 'Typical shifts are 2° to 3°, or to a benzylic or allylic position, and the group moves over by one carbon only.')
# ---- Ch 7, concepts
C7 = 'c7_concept'
tx(C7, 'HBr adds to propene with peroxides present. The product is:', ['1-bromopropane', '2-bromopropane', '1,2-dibromopropane', '3-bromopropene'], 'Br• adds first, to the end carbon, because that leaves the more stable 2° radical.')
tx(C7, 'Br<sub>2</sub> in water adds to propene. Where does the OH end up?', ['on C2, the more substituted carbon', 'on C1, the end carbon', 'on C3', 'on C1 and C2 equally'], 'Water opens the bromonium ion at the carbon that carries more positive charge.')
tx(C7, 'Hydroboration–oxidation of 1-methylcyclopentene gives:', ['trans-2-methylcyclopentan-1-ol', 'cis-2-methylcyclopentan-1-ol', '1-methylcyclopentan-1-ol', 'cyclopentylmethanol'], 'H and OH add to the same face, with OH on the less substituted carbon. That leaves CH<sub>3</sub> and OH trans.')
tx(C7, 'Which reagent turns an internal alkyne into a cis alkene?', ['H<sub>2</sub>, Lindlar catalyst', 'Na, NH<sub>3</sub>(l)', 'H<sub>2</sub>, Pt', 'HgSO<sub>4</sub>, H<sub>2</sub>SO<sub>4</sub>'], 'The poisoned catalyst adds two H to one face and stops at the alkene. Na in NH<sub>3</sub> gives the trans alkene.')
tx(C7, 'Which reagent turns an internal alkyne into a trans alkene?', ['Na, NH<sub>3</sub>(l)', 'H<sub>2</sub>, Lindlar catalyst', 'H<sub>2</sub>, Pd/C', 'BH<sub>3</sub>, then H<sub>2</sub>O<sub>2</sub>/NaOH'], 'The vinyl radical and anion take the trans shape, which is less crowded.')
tx(C7, 'mCPBA followed by H<sub>3</sub>O<sup>+</sup> turns cyclohexene into:', ['trans-cyclohexane-1,2-diol', 'cis-cyclohexane-1,2-diol', 'hexanedial', 'cyclohexanol'], 'Water opens the epoxide from the back side, so the two OH groups are anti.')
tx(C7, 'Br<sub>2</sub> adds to trans-but-2-ene. The 2,3-dibromobutane is:', ['the meso compound', 'a racemic mixture', 'a mixture of meso and racemic', 'optically active'], 'Anti addition to a trans alkene with equal ends gives meso. The cis alkene gives the racemic pair.')
tx(C7, 'Which alkene reacts fastest with HBr?', ['2-methylpropene', 'but-1-ene', 'propene', 'ethene'], 'The rate depends on the carbocation made in the slow step. 2-Methylpropene gives a 3° one.')
tx(C7, 'Ozonolysis of an alkene gives only propan-2-one (acetone). The alkene was:', ['2,3-dimethylbut-2-ene', 'but-2-ene', '2-methylpropene', 'propene'], 'Put two acetones together at their C=O carbons: (CH<sub>3</sub>)<sub>2</sub>C=C(CH<sub>3</sub>)<sub>2</sub>.')
tx(C7, 'Hydroboration–oxidation of a terminal alkyne with a bulky borane gives:', ['an aldehyde', 'a methyl ketone', 'a carboxylic acid', 'a trans alkene'], 'OH adds to the end carbon; that enol turns into the aldehyde.')
# ---- Ch 8, Williamson
WE = 'The Williamson synthesis is S<sub>N</sub>2: put the alkoxide (or phenoxide) on the hindered or aryl side and use a methyl or 1° halide. A 3° or 2° halide with an alkoxide gives mostly E2, and aryl halides do not undergo S<sub>N</sub>2.'
def wi(name, smi, big, bigx, small, smallx):
    c = [S('%sO^- Na^+ + %s' % (big, smallx)), S('%sO^- Na^+ + %s' % (small, bigx)), S('%sOH + %sOH, NaCl' % (big, small)), S('%s + %s, NaOH' % (bigx, smallx))]
    assert len(set(c)) == 4
    add('c8_will', {'s': 'What is the best Williamson ether synthesis of %s?' % name, 'c': c, 'e': WE, 'm': [M(smi)]})
wi('isopropyl methyl ether', 'COC(C)C', '(CH3)2CH', '(CH3)2CHBr', 'CH3', 'CH3I')
wi('ethoxybenzene', 'CCO' + Ph, 'C6H5', 'C6H5Br', 'CH3CH2', 'CH3CH2Br')
wi('cyclopentyl ethyl ether', 'CCOC1CCCC1', 'C5H9', 'C5H9Br', 'CH3CH2', 'CH3CH2I')
wi('benzyl tert-butyl ether', 'CC(C)(C)OC' + Ph, '(CH3)3C', '(CH3)3CBr', 'C6H5CH2', 'C6H5CH2Br')
wi('tert-butyl propyl ether', 'CCCOC(C)(C)C', '(CH3)3C', '(CH3)3CCl', 'CH3CH2CH2', 'CH3CH2CH2Br')
wi('butyl phenyl ether', 'CCCCO' + Ph, 'C6H5', 'C6H5Cl', 'CH3(CH2)3', 'CH3(CH2)3Br')
wi('allyl isopropyl ether', 'C=CCOC(C)C', '(CH3)2CH', '(CH3)2CHBr', 'CH2=CHCH2', 'CH2=CHCH2Br')
wi('cyclohexyl propyl ether', 'CCCOC1CCCCC1', 'C6H11', 'C6H11Br', 'CH3CH2CH2', 'CH3CH2CH2I')
wi('allyl phenyl ether', 'C=CCO' + Ph, 'C6H5', 'C6H5I', 'CH2=CHCH2', 'CH2=CHCH2Cl')
# ---- Ch 8, concepts
C8 = 'c8_concept'
tx(C8, 'Which is the best leaving group?', ['TsO<sup>−</sup>', 'HO<sup>−</sup>', 'CH<sub>3</sub>O<sup>−</sup>', 'H<sub>2</sub>N<sup>−</sup>'], 'The weakest base leaves best. Tosylate is the conjugate base of a strong acid.')
tx(C8, 'In acid, CH<sub>3</sub>O<sup>−</sup> opens an epoxide poorly but CH<sub>3</sub>OH does it well, because:', ['acid protonates the epoxide oxygen, making a better leaving group', 'acid makes CH<sub>3</sub>OH a stronger base', 'acid turns the epoxide into an alkene', 'CH<sub>3</sub>O<sup>−</sup> is not a nucleophile'], 'In acid the nucleophile is neutral CH<sub>3</sub>OH and the ring opens from its protonated form.')
tx(C8, 'In base, CH<sub>3</sub>O<sup>−</sup> attacks an unsymmetrical epoxide at:', ['the less substituted carbon', 'the more substituted carbon', 'the oxygen', 'both carbons equally'], 'In base it is a plain S<sub>N</sub>2 reaction, so the less crowded carbon wins. In acid it is the more substituted one.')
tx(C8, 'SOCl<sub>2</sub> with pyridine turns (R)-butan-2-ol into:', ['(S)-2-chlorobutane', '(R)-2-chlorobutane', 'racemic 2-chlorobutane', 'butan-2-one'], 'Chloride attacks from the back side of the activated carbon: inversion.')
tx(C8, 'Which alcohol reacts fastest with concentrated HCl?', ['2-methylpropan-2-ol (3°)', 'butan-2-ol (2°)', 'butan-1-ol (1°)', 'methanol'], 'The reaction goes through a carbocation, so 3° alcohols react in minutes at room temperature (the Lucas test).')
tx(C8, 'Which alcohol does not react with chromic acid, H<sub>2</sub>CrO<sub>4</sub>?', ['2-methylpropan-2-ol', 'propan-1-ol', 'propan-2-ol', 'cyclohexanol'], 'A 3° alcohol has no H on the C–OH carbon to remove.')
tx(C8, 'Heating an ether with excess HI first makes:', ['a protonated ether that I<sup>−</sup> attacks', 'an alkoxide ion', 'an epoxide', 'a radical'], 'Protonation makes ROH a good leaving group, then iodide cleaves the C–O bond.')
tx(C8, 'A Grignard reagent, RMgBr, is added to CH<sub>3</sub>OH. What forms?', ['R–H', 'R–CH<sub>3</sub>', 'R–OCH<sub>3</sub>', 'R–R'], 'Grignard reagents are very strong bases: they take the O–H proton before anything else can happen.')
tx(C8, 'PBr<sub>3</sub> works well for turning 1° and 2° alcohols into bromides because:', ['it avoids carbocations, so nothing rearranges', 'it goes through an S<sub>N</sub>1 mechanism', 'it oxidizes the alcohol first', 'it keeps the configuration'], 'P–O bond formation makes a good leaving group, then Br<sup>−</sup> attacks by S<sub>N</sub>2 with inversion.')
tx(C8, 'LiAlH<sub>4</sub> turns ethyl benzoate into:', ['benzyl alcohol and ethanol', 'benzaldehyde and ethanol', 'benzoic acid', 'ethyl benzyl ether'], 'Esters take two hydrides: the first makes an aldehyde, which is reduced at once to the alcohol.')
# ---- Ch 10
B_ = 'c10_nbs'; Bs = 'What is the major product with NBS and light (hν) in CCl<sub>4</sub>?'
BE = 'Br• takes the weak benzylic H, because the radical left behind is spread over the ring. That carbon then picks up Br from Br<sub>2</sub>.'
AE = 'Br• takes the weak allylic H, which leaves a resonance-stabilized radical, and that radical then picks up Br.'
rx(B_, Bs, 'CCC' + Ph, 'CCC(Br)' + Ph, ['CC(Br)C' + Ph, 'BrCCC' + Ph, 'CCCc1ccccc1Br'], BE)
rx(B_, Bs, 'CC(C)' + Ph, 'CC(C)(Br)' + Ph, ['BrCC(C)' + Ph, 'CC(C)c1ccccc1Br', 'CC(C)c1ccc(Br)cc1'], BE + ' Here it is 3° as well.')
rx(B_, Bs, 'C1CCc2ccccc2C1', 'BrC1CCCc2ccccc12', ['BrC1CCc2ccccc2C1', 'Brc1ccc2CCCCc2c1', 'Brc1cccc2CCCCc12'], BE)
rx(B_, Bs, 'Cc1ccc(Cl)cc1', 'BrCc1ccc(Cl)cc1', ['Cc1ccc(Cl)cc1Br', 'Cc1ccc(Br)cc1', 'ClCc1ccc(Br)cc1'], BE + ' The Cl on the ring is not touched.')
rx(B_, Bs, 'c1ccccc1Cc1ccccc1', 'c1ccccc1C(Br)c1ccccc1', ['Brc1ccc(Cc2ccccc2)cc1', 'Brc1ccccc1Cc1ccccc1', 'c1ccccc1C(Br)(Br)c1ccccc1'], BE + ' This radical is shared by two rings.')
rx(B_, Bs, 'C1=CCCCCCC1', 'BrC1C=CCCCCC1', ['BrC1CCC=CCCC1', 'BrC1=CCCCCCC1', 'BrC1CCCCCCC1Br'], AE)
rx(B_, Bs, 'CC(C)=C(C)C', 'CC(C)=C(C)CBr', ['CC(C)(Br)C(C)(C)Br', 'CC(C)C(C)(C)Br', 'CC(=CBr)C(C)C'], AE)
rx(B_, Bs, 'Cc1ccc(cc1)C(C)(C)C', 'BrCc1ccc(cc1)C(C)(C)C', ['Cc1ccc(cc1)C(C)(C)CBr', 'Cc1ccc(cc1Br)C(C)(C)C', 'Cc1ccc(cc1)C(C)(C)Br'], BE + ' The tert-butyl group has no H on its benzylic carbon.')
CC = 'c10_concept'
tx(CC, 'Cl<sub>2</sub> and light react with propane. Which step is the initiation?', ['Cl<sub>2</sub> → 2 Cl•', 'Cl• + C<sub>3</sub>H<sub>8</sub> → HCl + C<sub>3</sub>H<sub>7</sub>•', 'C<sub>3</sub>H<sub>7</sub>• + Cl<sub>2</sub> → C<sub>3</sub>H<sub>7</sub>Cl + Cl•', 'C<sub>3</sub>H<sub>7</sub>• + Cl• → C<sub>3</sub>H<sub>7</sub>Cl'], 'Initiation makes radicals from a molecule that had none.')
tx(CC, 'Which step is a propagation step?', ['CH<sub>3</sub>• + Cl<sub>2</sub> → CH<sub>3</sub>Cl + Cl•', 'Cl<sub>2</sub> → 2 Cl•', 'CH<sub>3</sub>• + CH<sub>3</sub>• → C<sub>2</sub>H<sub>6</sub>', 'CH<sub>3</sub>• + Cl• → CH<sub>3</sub>Cl'], 'Propagation uses one radical and makes another, which keeps the chain going.')
tx(CC, 'Br<sub>2</sub> and light react with 2-methylbutane. The major product has Br on:', ['the 3° carbon', 'a 1° carbon', 'the 2° carbon', 'every carbon equally'], 'Bromination strongly prefers the most stable radical, here the 3° one.')
tx(CC, 'A radical at a carbon that was a single stereocenter reacts with Br<sub>2</sub>. The product is:', ['racemic', 'all retention', 'all inversion', 'always meso'], 'A carbon radical is flat or flips very fast, so Br can add from either side.')
tx(CC, 'How do antioxidants such as vitamin E stop a radical chain?', ['They give an H atom and become a very stable radical', 'They absorb all the light', 'They add to the C=C', 'They make the solution basic'], 'The new radical is too stable to carry the chain on.')
tx(CC, 'Which C–H bond is the weakest?', ['the benzylic C–H of toluene', 'a 3° C–H of 2-methylpropane', 'a C–H of methane', 'an aromatic C–H of benzene'], 'The weaker the bond, the more stable the radical left behind. Benzylic is about 375 kJ/mol; an aromatic C–H is about 470.')
tx(CC, 'Propane is chlorinated (2° H reacts about 4 times as fast as 1° H). About what percentage is 2-chloropropane?', ['57%', '25%', '80%', '97%'], 'Count × rate: six 1° H give 6 × 1 = 6, two 2° H give 2 × 4 = 8. 8/14 = 57%.')
tx(CC, 'Propane is brominated (2° H reacts about 82 times as fast as 1° H). About what percentage is 2-bromopropane?', ['96%', '57%', '25%', '50%'], 'Six 1° H give 6 × 1 = 6, two 2° H give 2 × 82 = 164. 164/170 = 96%.')
tx(CC, 'Why does NBS with light add Br next to a C=C instead of across it?', ['It keeps Br<sub>2</sub> very dilute, so H abstraction wins', 'NBS is a strong acid', 'NBS blocks the π bond', 'It only works without a C=C'], 'Adding across the C=C needs plenty of Br<sub>2</sub>. At low concentration the first addition step simply reverses.')
# ---- Ch 9, order of shifts
def sh(smi, lst):
    lst = sorted(lst, key=lambda a: -a[1]); Chem.MolFromSmiles(smi)
    add('f_shiftord', {'s': 'Each copy highlights a different carbon. Put the H atoms on those carbons in order from most downfield (largest δ) to most upfield.', 'c': [{'m': M(smi, i)} for i, _ in lst], 'ends': ['largest δ', 'smallest δ'],
        'e': 'Expected shifts: ' + ', '.join('δ %g' % d for _, d in lst) + '. Aromatic or aldehyde H > H on C–O or C–X > H next to C=O or a ring > plain alkyl H.', 'h': 'For each highlighted carbon, list what it is bonded to. Electronegative atoms on the same carbon matter most.', 'f': 'order'})
sh('ClCCC', [(1, 3.5), (2, 1.8), (3, 1.0)])
sh('CC(=O)OCC', [(4, 4.1), (0, 2.0), (5, 1.3)])
sh('CCc1ccccc1', [(4, 7.2), (1, 2.6), (0, 1.2)])
sh('CCC=O', [(2, 9.8), (1, 2.5), (0, 1.1)])
sh('COc1ccc(C)cc1', [(3, 6.8), (0, 3.8), (6, 2.3)])
sh('COCc1ccccc1', [(5, 7.3), (2, 4.5), (0, 3.4)])
sh('CC(C)CCl', [(3, 3.4), (1, 1.9), (0, 1.0)])
sh('CC(=O)CCCl', [(4, 3.7), (3, 2.9), (0, 2.2)])
sh('CC(C)C=O', [(3, 9.6), (1, 2.4), (0, 1.1)])
sh('CCC[N+](=O)[O-]', [(2, 4.4), (1, 2.0), (0, 1.0)])
sh('O=Cc1ccc(C)cc1', [(1, 9.9), (3, 7.8), (6, 2.4)])
sh('C=CCOC', [(0, 5.2), (2, 3.9), (4, 3.3)])

s = open(P, encoding='utf-8').read().replace('methoxybenzene (methoxybenzene)', 'methoxybenzene (anisole)')
esc = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
def block(i):
    m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % i, s, re.S)
    return m, json.loads(m[2])
m, core = block('kb-core'); chof = {t['id']: t['ch'] for t in core['types']}; new = {}
ref = lambda o: set(re.findall(r'm[0-9a-f]{8}', json.dumps(o)))
import collections
use = collections.defaultdict(set)
for t, qs in OUT.items():
    for k in ref(qs): use[k].add(chof[t])
for ch in sorted({chof[t] for t in OUT}):
    m, b = block('kb-ch%d' % ch)
    for t, qs in OUT.items():
        if chof[t] != ch: continue
        have = {json.dumps([q['s'], q['c'], q.get('m')], ensure_ascii=False, sort_keys=True) for q in b['qs'][t]}
        b['qs'][t] += [q for q in qs if json.dumps([q['s'], q['c'], q.get('m')], ensure_ascii=False, sort_keys=True) not in have]
        new[t] = len(b['qs'][t])
        for k in ref(qs):
            if k in core['mols']: continue
            if len(use[k]) > 1: core['mols'][k] = MOLS[k]
            else: b['mols'][k] = MOLS[k]; core['idx'][k] = ch
    s = s[:m.start(2)] + esc(b) + s[m.end(2):]
for t in core['types']:
    if t['id'] in new: t['n'] = new[t['id']]
m, _ = block('kb-core'); s = s[:m.start(2)] + esc(core) + s[m.end(2):]
open(P, 'w', encoding='utf-8').write(s)
print(new, len(MOLS), 'drawings')
