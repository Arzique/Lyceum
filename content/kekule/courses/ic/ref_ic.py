"""Reference sheet, side panel and activity decks for Inorganic Chemistry."""
from common import table, inline

def T(head, rows): return table(head, rows)

CONST = T(['Constant', 'Value'], [
    ['Planck, h', '6.626 × 10^{−34} J·s'], ['Speed of light, c', '2.998 × 10^{8} m/s'],
    ['Rydberg, R_{H}', '1.097 × 10^{5} cm^{−1} (13.6 eV)'], ['Bohr magneton, μ_{B}', '9.274 × 10^{−24} J/T'],
    ['Faraday, F', '96,485 C/mol e^{−}'], ['Gas constant, R', '8.314 J/(mol·K)'],
    ['g for a free electron', '2.0023'], ['1 eV', '8,066 cm^{−1} = 96.49 kJ/mol'],
    ['RT/F at 25 °C', '0.0257 V (0.0592 V per decade)'], ['Avogadro, N_{A}', '6.022 × 10^{23} mol^{−1}']])

SLATER = T(['Electron being screened', 'Group', 'Contribution to σ'], [
    ['s or p valence', 'same (n) group', '0.35 each (0.30 for 1s)'],
    ['s or p valence', '(n − 1) group', '0.85 each'],
    ['s or p valence', '(n − 2) or lower', '1.00 each'],
    ['d or f valence', 'same group', '0.35 each'],
    ['d or f valence', 'any lower group', '1.00 each']]) + '<p>Z<sub>eff</sub> = Z − σ. Group the configuration as (1s)(2s,2p)(3s,3p)(3d)(4s,4p)(4d)(4f)…</p>'

QN = T(['Quantum number', 'Symbol', 'Allowed values', 'What it fixes'], [
    ['principal', 'n', '1, 2, 3, …', 'shell: energy and size'],
    ['orbital angular momentum', 'ℓ', '0 … n − 1', 'subshell shape (s, p, d, f)'],
    ['magnetic', 'm_{ℓ}', '−ℓ … +ℓ', 'orientation (2ℓ + 1 orbitals)'],
    ['spin', 'm_{s}', '+½ or −½', 'electron spin'],
    ['nodes', '', 'radial n − ℓ − 1, angular ℓ', 'total n − 1']])

MO = T(['Species', 'Valence configuration', 'Bond order', 'Magnetism'], [
    ['H_{2}', '1σ_{g}^{2}', '1', 'diamagnetic'],
    ['He_{2}', '1σ_{g}^{2}1σ_{u}^{*2}', '0', 'does not exist'],
    ['Li_{2}', '1σ_{g}^{2}', '1', 'diamagnetic'],
    ['B_{2}', '1σ_{g}^{2}1σ_{u}^{*2}1π_{u}^{2}', '1', 'paramagnetic (2 unpaired)'],
    ['C_{2}', '…1π_{u}^{4}', '2', 'diamagnetic'],
    ['N_{2}', '…1π_{u}^{4}2σ_{g}^{2}', '3', 'diamagnetic'],
    ['O_{2}', '…2σ_{g}^{2}1π_{u}^{4}1π_{g}^{*2}', '2', 'paramagnetic (2 unpaired)'],
    ['F_{2}', '…1π_{g}^{*4}', '1', 'diamagnetic'],
    ['NO', '…1π^{*1}', '2.5', 'paramagnetic (1 unpaired)'],
    ['CO', 'isoelectronic with N_{2}', '3', 'diamagnetic']]) + '<p>Order through N<sub>2</sub> (s–p mixing): σ, σ*, π, σ, π*, σ*. From O<sub>2</sub> on: σ, σ*, σ, π, π*, σ*. Bond order = ½(n − n*).</p>'

PG = T(['Step', 'Question', 'Outcome'], [
    ['1', 'Linear?', 'centre of inversion → D_{∞h}; otherwise C_{∞v}'],
    ['2', 'Two or more C_{n} with n > 2?', 'no i → T_{d}; i and C_{5} → I_{h}; i without C_{5} → O_{h}'],
    ['3', 'Principal C_{n} with n C_{2} axes perpendicular to it?', 'σ_{h} → D_{nh}; σ_{d} only → D_{nd}; neither → D_{n}'],
    ['4', 'Principal C_{n}, no perpendicular C_{2}', 'σ_{h} → C_{nh}; σ_{v} → C_{nv}; S_{2n} → S_{2n}; none → C_{n}'],
    ['5', 'No rotation axis', 'σ → C_{s}; i → C_{i}; neither → C_{1}']])

C2V = T(['C_{2v}', 'E', 'C_{2}', 'σ_{v}(xz)', 'σ_{v}′(yz)', 'linear', 'quadratic'], [
    ['A_{1}', '1', '1', '1', '1', 'z', 'x^{2}, y^{2}, z^{2}'],
    ['A_{2}', '1', '1', '−1', '−1', 'R_{z}', 'xy'],
    ['B_{1}', '1', '−1', '1', '−1', 'x, R_{y}', 'xz'],
    ['B_{2}', '1', '−1', '−1', '1', 'y, R_{x}', 'yz']])
C3V = T(['C_{3v}', 'E', '2C_{3}', '3σ_{v}', 'linear', 'quadratic'], [
    ['A_{1}', '1', '1', '1', 'z', 'x^{2} + y^{2}, z^{2}'],
    ['A_{2}', '1', '1', '−1', 'R_{z}', ''],
    ['E', '2', '−1', '0', '(x, y), (R_{x}, R_{y})', '(x^{2} − y^{2}, xy), (xz, yz)']])
SYMRULES = '<p><b>Polar</b> only in C_{1}, C_{s}, C_{n}, C_{nv} (no inversion centre, dipole must lie on every symmetry element). <b>Chiral</b> only if there is no S_{n} (so no mirror plane and no inversion centre). Vibrations: 3N − 6 (3N − 5 if linear). <b>IR active</b> if the mode transforms as x, y or z; <b>Raman active</b> if it transforms as a quadratic function. With a centre of inversion, no mode is both (rule of mutual exclusion).</p>'

LIG = T(['Ligand', 'Donor atom(s)', 'Denticity', 'Name in a complex'], [
    ['H_{2}O', 'O', '1', 'aqua'], ['NH_{3}', 'N', '1', 'ammine'], ['CO', 'C', '1', 'carbonyl'],
    ['Cl^{−}, Br^{−}, F^{−}', 'halide', '1', 'chlorido, bromido, fluorido'], ['CN^{−}', 'C', '1', 'cyanido'],
    ['NO_{2}^{−}', 'N or O (ambidentate)', '1', 'nitrito-κN / nitrito-κO'], ['SCN^{−}', 'S or N (ambidentate)', '1', 'thiocyanato-κS / -κN'],
    ['OH^{−}', 'O', '1', 'hydroxido'], ['py (pyridine)', 'N', '1', 'pyridine'],
    ['en (ethylenediamine)', '2 N', '2', 'ethylenediamine'], ['ox^{2−} (oxalate)', '2 O', '2', 'oxalato'],
    ['bpy, phen', '2 N', '2', 'bipyridine, phenanthroline'], ['dien', '3 N', '3', 'diethylenetriamine'],
    ['EDTA^{4−}', '2 N + 4 O', '6', 'ethylenediaminetetraacetato']])

SPECTRO = '<p><b>Spectrochemical series</b> (small Δ to large Δ):<br>I^{−} &lt; Br^{−} &lt; S^{2−} &lt; SCN^{−} &lt; Cl^{−} &lt; F^{−} &lt; OH^{−} &lt; ox^{2−} &lt; H_{2}O &lt; NCS^{−} &lt; py ≈ NH_{3} &lt; en &lt; bpy &lt; phen &lt; NO_{2}^{−} &lt; CN^{−} ≈ CO.<br>π donors (halides, OH^{−}, O^{2−}) lower Δ_{o}; π acceptors (CO, CN^{−}, bpy, phen) raise it.</p><p><b>Metal order:</b> Mn^{2+} &lt; Ni^{2+} &lt; Co^{2+} &lt; Fe^{2+} &lt; V^{2+} &lt; Fe^{3+} &lt; Co^{3+} &lt; Mn^{4+} &lt; Rh^{3+} &lt; Pd^{4+} &lt; Ir^{3+} &lt; Pt^{4+}. Δ grows with oxidation state and down a group (3d &lt; 4d &lt; 5d, about +50% each row).</p>'

LFSE = T(['d^{n}', 'Octahedral high spin (t_{2g}, e_{g})', 'LFSE', 'Unpaired e^{−}', 'Low spin', 'LFSE', 'Unpaired e^{−}'], [
    ['d^{1}', 't_{2g}^{1}', '−0.4Δ_{o}', '1', 'same', '−0.4Δ_{o}', '1'],
    ['d^{2}', 't_{2g}^{2}', '−0.8Δ_{o}', '2', 'same', '−0.8Δ_{o}', '2'],
    ['d^{3}', 't_{2g}^{3}', '−1.2Δ_{o}', '3', 'same', '−1.2Δ_{o}', '3'],
    ['d^{4}', 't_{2g}^{3}e_{g}^{1}', '−0.6Δ_{o}', '4', 't_{2g}^{4}', '−1.6Δ_{o} + P', '2'],
    ['d^{5}', 't_{2g}^{3}e_{g}^{2}', '0', '5', 't_{2g}^{5}', '−2.0Δ_{o} + 2P', '1'],
    ['d^{6}', 't_{2g}^{4}e_{g}^{2}', '−0.4Δ_{o}', '4', 't_{2g}^{6}', '−2.4Δ_{o} + 2P', '0'],
    ['d^{7}', 't_{2g}^{5}e_{g}^{2}', '−0.8Δ_{o}', '3', 't_{2g}^{6}e_{g}^{1}', '−1.8Δ_{o} + P', '1'],
    ['d^{8}', 't_{2g}^{6}e_{g}^{2}', '−1.2Δ_{o}', '2', 'same', '−1.2Δ_{o}', '2'],
    ['d^{9}', 't_{2g}^{6}e_{g}^{3}', '−0.6Δ_{o}', '1', 'same', '−0.6Δ_{o}', '1'],
    ['d^{10}', 't_{2g}^{6}e_{g}^{4}', '0', '0', 'same', '0', '0']]) + '<p>e_{g} sits +0.6Δ_{o} and t_{2g} −0.4Δ_{o} relative to the barycentre. Tetrahedral: e at −0.6Δ_{t}, t_{2} at +0.4Δ_{t}, Δ_{t} ≈ (4/9)Δ_{o}, always high spin. Jahn–Teller distortion is strong for e_{g} degeneracy: high-spin d^{4}, low-spin d^{7}, d^{9}.</p>'

TERMS = T(['L', 'Term letter', 'Degeneracy (2L + 1)', 'Splits in O_{h} into'], [
    ['0', 'S', '1', 'A_{1g}'], ['1', 'P', '3', 'T_{1g}'], ['2', 'D', '5', 'T_{2g} + E_{g}'],
    ['3', 'F', '7', 'A_{2g} + T_{1g} + T_{2g}'], ['4', 'G', '9', 'A_{1g} + E_{g} + T_{1g} + T_{2g}']]) + '<p>Term symbol <sup>2S+1</sup>L. Hund: maximum S first, then maximum L, then J = |L − S| for less than half-filled shells and J = L + S for more than half-filled. Free-ion ground terms: d^{1}, d^{9} <sup>2</sup>D; d^{2}, d^{8} <sup>3</sup>F; d^{3}, d^{7} <sup>4</sup>F; d^{4}, d^{6} <sup>5</sup>D; d^{5} <sup>6</sup>S.</p>'

SEL = T(['Rule', 'Statement', 'Typical ε (dm³/mol·cm)'], [
    ['spin', 'ΔS = 0; singlet → triplet is forbidden', 'spin forbidden: &lt; 1'],
    ['Laporte', 'in a centrosymmetric complex g ↔ u only (d–d forbidden)', 'vibronically relaxed: 10–100'],
    ['relaxations', 'vibrations that remove the inversion centre, static distortion, d–p mixing (tetrahedral, no centre)', 'tetrahedral d–d: 100–1000'],
    ['charge transfer', 'spin and Laporte allowed', '1,000–50,000']])

EQS = T(['Topic', 'Equations'], [
    ['Atoms', 'E_{n} = −13.6 eV × Z_{eff}^{2}/n^{2}; Z_{eff} = Z − σ (Slater); radial nodes = n − ℓ − 1'],
    ['Bonding', 'bond order = ½(n − n*); μ = Q·d'],
    ['Solids', 'ΔH_{L} ∝ |z_{+}z_{−}|/(r_{+} + r_{−}); Born–Haber: ΔH_{L} closes the cycle; radius ratio for a cube 0.732, octahedral hole 0.414, tetrahedral hole 0.225'],
    ['Acids', 'K_{a}K_{b} = K_{w}; pK_{a} ≈ 8 − 5p for an oxoacid O_{p}E(OH)_{q}; pK_{a}(next proton) ≈ pK_{a} + 5'],
    ['Redox', 'ΔG° = −nFE°; E = E° − (0.0592/n)log Q; ln K = nFE°/RT; E(Latimer, combined) = Σn_{i}E_{i}/Σn_{i}'],
    ['Symmetry', 'vibrations 3N − 6 (3N − 5 linear); n(Γ_{i}) = (1/h)Σ g_{c} χ(R) χ_{i}(R)'],
    ['Ligand field', 'LFSE = (−0.4n_{t2g} + 0.6n_{eg})Δ_{o} + mP; Δ_{t} ≈ (4/9)Δ_{o}; μ_{S} = √(n(n + 2)) μ_{B}'],
    ['Spectroscopy', 'E_{k} = hν − E_{i} (PES); ΔE = g μ_{B} B_{0} = hν (EPR); lines = 2I + 1; CV: E_{1/2} = (E_{pa} + E_{pc})/2, ΔE_{p} = 59 mV/n']])

REF = {
    'sub': 'Slater’s rules, MO orders, point-group flow chart, character tables, ligands, the spectrochemical series, LFSE and the key equations.',
    'cards': [
        {'t': 'Constants', 'h': CONST},
        {'t': 'Quantum numbers and nodes', 'h': QN},
        {'t': 'Slater’s rules for Z<sub>eff</sub>', 'h': SLATER},
        {'t': 'Diatomic MO configurations', 'h': MO, 'w': 2},
        {'t': 'Assigning a point group', 'h': PG},
        {'t': 'Character tables: C<sub>2v</sub> and C<sub>3v</sub>', 'h': C2V + C3V + inline(SYMRULES), 'w': 2},
        {'t': 'Common ligands', 'h': LIG},
        {'t': 'Spectrochemical series', 'h': inline(SPECTRO)},
        {'t': 'd-electron configurations and LFSE', 'h': LFSE, 'w': 2},
        {'t': 'Terms and their splitting', 'h': TERMS},
        {'t': 'Selection rules and band intensities', 'h': SEL},
        {'t': 'Key equations', 'h': EQS, 'w': 2},
    ]}
REF['side'] = [['Constants', CONST], ['Quantum numbers', QN], ['Slater’s rules', SLATER], ['Diatomic MOs', MO], ['Point groups', PG],
               ['Character tables', C2V + C3V + inline(SYMRULES)], ['Ligands', LIG], ['Spectrochemical series', inline(SPECTRO)],
               ['LFSE table', LFSE], ['Terms', TERMS], ['Selection rules', SEL], ['Key equations', EQS]]
REF['sideSub'] = 'Formula weights for any formula, plus the inorganic tables'

RANK_KINDS = [('trend', 'Periodic trends'), ('acid', 'Acid and base strength'), ('lat', 'Lattice and bond energies'),
              ('delta', 'Ligand field strength'), ('redox', 'Redox and potentials'), ('misc', 'Other')]

ORDER = ['dcount', 'unpaired', 'bo']
DECKS = {
    'dcount': {'title': 'd-electron count', 'color': '#38bdf8', 'mode': 'num', 'tol': 1e-9,
               'desc': 'Type the number of d electrons on the metal in the ion or complex shown.', 'ph': 'a whole number',
               'help': 'Group number minus the oxidation state. Work out the metal’s oxidation state first from the ligand charges and the overall charge.'},
    'unpaired': {'title': 'Count the unpaired electrons', 'color': '#fb7185', 'mode': 'num', 'tol': 1e-9,
                 'desc': 'Type how many unpaired electrons the complex has, given its geometry and field strength.', 'ph': 'a whole number',
                 'help': 'Fill t_{2g} before e_{g} in a strong field; follow Hund’s rule in a weak field. Tetrahedral complexes are always high spin.'},
    'bo': {'title': 'Bond order sprint', 'color': '#34d399', 'mode': 'num', 'tol': 1e-9,
           'desc': 'Type the bond order of the diatomic species shown.', 'ph': 'a number, e.g. 2.5',
           'help': 'Bond order = ½(bonding − antibonding electrons). Count valence electrons, fill the MO diagram in order, then subtract.'},
}
