"""Reference sheet and side-panel data for General Chemistry."""
from common import table, inline, cf

def T(head, rows): return table(head, rows)

CONST = T(['Constant', 'Value'], [
    ['Avogadro, N_{A}', '6.022 × 10^{23} mol^{−1}'],
    ['Gas constant, R', '0.08206 L·atm/(mol·K) = 8.314 J/(mol·K)'],
    ['Faraday, F', '96,485 C/mol e^{−}'],
    ['Planck, h', '6.626 × 10^{−34} J·s'],
    ['Speed of light, c', '2.998 × 10^{8} m/s'],
    ['Electron charge, e', '1.602 × 10^{−19} C'],
    ['K_{w} at 25 °C', '1.0 × 10^{−14}'],
    ['Water: c_{s}', '4.184 J/(g·°C)'],
    ['Water: K_{f}, K_{b}', '1.86, 0.512 °C·kg/mol'],
    ['1 atm', '760 torr = 760 mmHg = 101.325 kPa'],
    ['STP molar volume', '22.4 L/mol (0 °C, 1 atm)'],
    ['1 amu', '1.6605 × 10^{−27} kg = 931.5 MeV/c^{2}']])

ION = T(['Polyatomic ion', 'Formula'], [
    ['ammonium', '{{NH4^+}}'], ['hydronium', '{{H3O^+}}'], ['hydroxide', '{{OH^-}}'], ['cyanide', '{{CN^-}}'],
    ['nitrate / nitrite', '{{NO3^-}} / {{NO2^-}}'], ['sulfate / sulfite', '{{SO4^2-}} / {{SO3^2-}}'], ['hydrogen sulfate', '{{HSO4^-}}'],
    ['phosphate', '{{PO4^3-}}'], ['hydrogen phosphate', '{{HPO4^2-}}'], ['dihydrogen phosphate', '{{H2PO4^-}}'],
    ['carbonate / bicarbonate', '{{CO3^2-}} / {{HCO3^-}}'], ['acetate', '{{CH3COO^-}}'], ['oxalate', '{{C2O4^2-}}'],
    ['perchlorate / chlorate', '{{ClO4^-}} / {{ClO3^-}}'], ['chlorite / hypochlorite', '{{ClO2^-}} / {{ClO^-}}'],
    ['permanganate', '{{MnO4^-}}'], ['chromate / dichromate', '{{CrO4^2-}} / {{Cr2O7^2-}}'], ['thiosulfate', '{{S2O3^2-}}'], ['peroxide', '{{O2^2-}}']])

SOL = T(['Usually soluble', 'Exceptions'], [
    ['Group 1 and {{NH4^+}} salts', 'none'], ['nitrates, acetates, perchlorates', 'none common'],
    ['chlorides, bromides, iodides', 'Ag^{+}, {{Pb^2+}}, {{Hg2^2+}}'], ['sulfates', 'Ba^{2+}, Sr^{2+}, Pb^{2+}, Ca^{2+} (slightly), Ag^{+}']]) + T(['Usually insoluble', 'Exceptions'], [
    ['carbonates, phosphates, sulfides', 'Group 1, {{NH4^+}} (sulfides also Group 2)'], ['hydroxides', 'Group 1, {{NH4^+}}; Ba^{2+}, Sr^{2+}, Ca^{2+} moderately']])

KA = T(['Acid', 'K_{a}', 'pK_{a}'], [
    ['{{HSO4^-}}', '1.2 × 10^{−2}', '1.92'], ['{{H3PO4}}', '7.5 × 10^{−3}', '2.12'], ['HF', '6.8 × 10^{−4}', '3.17'], ['{{HNO2}}', '4.5 × 10^{−4}', '3.35'],
    ['HCOOH', '1.8 × 10^{−4}', '3.74'], ['{{CH3COOH}}', '1.8 × 10^{−5}', '4.74'], ['{{H2CO3}}', '4.3 × 10^{−7}', '6.37'],
    ['{{H2PO4^-}}', '6.2 × 10^{−8}', '7.21'], ['HOCl', '3.0 × 10^{−8}', '7.52'], ['{{NH4^+}}', '5.6 × 10^{−10}', '9.25'], ['HCN', '4.9 × 10^{−10}', '9.31'],
    ['{{HCO3^-}}', '5.6 × 10^{−11}', '10.25'], ['{{HPO4^2-}}', '4.2 × 10^{−13}', '12.38']])
KB = T(['Base', 'K_{b}'], [['{{NH3}}', '1.8 × 10^{−5}'], ['{{CH3NH2}}', '4.4 × 10^{−4}'], ['pyridine', '1.7 × 10^{−9}'], ['aniline', '4.3 × 10^{−10}']])
STRONG = '<p><b>Strong acids:</b> HCl, HBr, HI, {{HNO3}}, {{HClO4}}, {{H2SO4}} (first proton). <b>Strong bases:</b> Group 1 hydroxides, Ca, Sr, Ba hydroxides.</p>'

E0 = T(['Half-reaction', 'E° (V)'], [
    ['{{F2}} + 2e^{−} → 2F^{−}', '+2.87'], ['{{MnO4^-}} + 8H^{+} + 5e^{−} → {{Mn^2+}} + 4{{H2O}}', '+1.51'], ['{{Cl2}} + 2e^{−} → 2Cl^{−}', '+1.36'],
    ['{{Cr2O7^2-}} + 14H^{+} + 6e^{−} → 2Cr^{3+} + 7{{H2O}}', '+1.33'], ['{{O2}} + 4H^{+} + 4e^{−} → 2{{H2O}}', '+1.23'], ['{{Br2}} + 2e^{−} → 2Br^{−}', '+1.07'],
    ['Ag^{+} + e^{−} → Ag', '+0.80'], ['Fe^{3+} + e^{−} → Fe^{2+}', '+0.77'], ['{{I2}} + 2e^{−} → 2I^{−}', '+0.54'], ['Cu^{2+} + 2e^{−} → Cu', '+0.34'],
    ['2H^{+} + 2e^{−} → {{H2}}', '0.00'], ['Pb^{2+} + 2e^{−} → Pb', '−0.13'], ['Sn^{2+} + 2e^{−} → Sn', '−0.14'], ['Ni^{2+} + 2e^{−} → Ni', '−0.26'],
    ['Fe^{2+} + 2e^{−} → Fe', '−0.45'], ['Zn^{2+} + 2e^{−} → Zn', '−0.76'], ['2{{H2O}} + 2e^{−} → {{H2}} + 2OH^{−}', '−0.83'], ['Al^{3+} + 3e^{−} → Al', '−1.66'],
    ['Mg^{2+} + 2e^{−} → Mg', '−2.37'], ['Na^{+} + e^{−} → Na', '−2.71'], ['Li^{+} + e^{−} → Li', '−3.04']])

THERMO = T(['Substance', 'ΔH°_{f} (kJ/mol)', 'S° (J/mol·K)', 'ΔG°_{f} (kJ/mol)'], [
    ['{{H2O}}(l)', '−285.8', '69.9', '−237.1'], ['{{H2O}}(g)', '−241.8', '188.8', '−228.6'], ['{{CO2}}(g)', '−393.5', '213.8', '−394.4'],
    ['CO(g)', '−110.5', '197.7', '−137.2'], ['{{CH4}}(g)', '−74.8', '186.3', '−50.8'], ['{{C2H6}}(g)', '−84.7', '229.6', '−32.8'],
    ['{{C3H8}}(g)', '−103.8', '270.3', '−23.4'], ['{{C2H5OH}}(l)', '−277.7', '160.7', '−174.8'], ['{{C6H12O6}}(s)', '−1273', '212', '−910'],
    ['{{NH3}}(g)', '−46.1', '192.5', '−16.5'], ['NO(g)', '+90.3', '210.8', '+86.6'], ['{{NO2}}(g)', '+33.2', '240.1', '+51.3'],
    ['{{SO2}}(g)', '−296.8', '248.2', '−300.2'], ['{{SO3}}(g)', '−395.7', '256.8', '−371.1'], ['HCl(g)', '−92.3', '186.9', '−95.3'],
    ['NaCl(s)', '−411.2', '72.1', '−384.1'], ['{{CaCO3}}(s)', '−1206.9', '92.9', '−1128.8'], ['CaO(s)', '−635.1', '38.2', '−604.0'],
    ['{{Fe2O3}}(s)', '−824.2', '87.4', '−742.2'], ['{{O2}}(g), {{N2}}(g), {{H2}}(g), C(graphite)', '0', '205.0, 191.5, 130.6, 5.7', '0']])

EQS = T(['Topic', 'Equations'], [
    ['Gases', 'PV = nRT; P_{1}V_{1}/T_{1} = P_{2}V_{2}/T_{2}; d = PM/RT; u_{rms} = √(3RT/M); rate_{1}/rate_{2} = √(M_{2}/M_{1})'],
    ['Heat', 'q = mcΔT; q = CΔT; ΔH°_{rxn} = ΣnΔH°_{f}(products) − ΣnΔH°_{f}(reactants); ΔE = q + w, w = −PΔV'],
    ['Light', 'c = λν; E = hν; E_{n} = −2.18 × 10^{−18} J (Z^{2}/n^{2}); λ = h/mv'],
    ['Solutions', 'M = mol/L; m = mol/kg solvent; ΔT_{f} = iK_{f}m; ΔT_{b} = iK_{b}m; Π = iMRT; P_{A} = X_{A}P°_{A}; S = k_{H}P'],
    ['Kinetics', 'ln[A] = ln[A]_{0} − kt; 1/[A] = 1/[A]_{0} + kt; t_{½} = 0.693/k; ln(k_{2}/k_{1}) = (E_{a}/R)(1/T_{1} − 1/T_{2})'],
    ['Equilibrium', 'K_{p} = K_{c}(RT)^{Δn}; pH = −log[H_{3}O^{+}]; pH + pOH = 14; K_{a}K_{b} = K_{w}; pH = pK_{a} + log([A^{−}]/[HA])'],
    ['Thermodynamics', 'ΔG = ΔH − TΔS; ΔG° = −RT ln K; ΔG = ΔG° + RT ln Q; ΔS°_{rxn} = ΣnS°(products) − ΣnS°(reactants)'],
    ['Electrochemistry', 'E°_{cell} = E°_{cathode} − E°_{anode}; ΔG° = −nFE°; E = E° − (0.0592/n) log Q at 25 °C; q = It'],
    ['Nuclear', 'N = N_{0}e^{−kt}; t_{½} = 0.693/k; ΔE = Δmc^{2}']])

REF = {
    'sub': 'Constants, ions, solubility rules, K<sub>a</sub>, E° and thermodynamic data used across the course.',
    'cards': [
        {'t': 'Constants and conversions', 'h': CONST},
        {'t': 'Common polyatomic ions', 'h': ION},
        {'t': 'Solubility rules (water, 25 °C)', 'h': SOL},
        {'t': 'Acid and base constants (25 °C)', 'h': KA + KB + inline(STRONG)},
        {'t': 'Standard reduction potentials (25 °C)', 'h': E0},
        {'t': 'Thermodynamic data (25 °C)', 'h': THERMO, 'w': 2},
        {'t': 'Key equations', 'h': EQS, 'w': 1},
    ]}
REF['side'] = [['Constants', CONST], ['Polyatomic ions', ION], ['Solubility rules', SOL], ['K<sub>a</sub> and K<sub>b</sub>', KA + KB], ['Reduction potentials', E0], ['Key equations', EQS]]
REF['sideSub'] = 'Formula weights for any formula, plus constants and tables'

RANK_KINDS = [('size', 'Atomic and ionic size'), ('ie', 'Ionization energy and electronegativity'), ('bp', 'Boiling point and IMFs'),
              ('acid', 'Acid and base strength'), ('ent', 'Entropy'), ('lat', 'Lattice energy and bonds'), ('misc', 'Rates, solubility and more')]
