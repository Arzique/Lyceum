"""Shared data for the Inorganic Chemistry course."""

# Z, symbol, name, condensed configuration, first ionization energy (kJ/mol),
# electron affinity (kJ/mol, positive = exothermic attachment), Pauling electronegativity, covalent radius (pm)
EL = [
    (1, 'H', 'hydrogen', '1s^{1}', 1312, 73, 2.20, 31),
    (2, 'He', 'helium', '1s^{2}', 2372, -48, None, 28),
    (3, 'Li', 'lithium', '[He]2s^{1}', 520, 60, 0.98, 128),
    (4, 'Be', 'beryllium', '[He]2s^{2}', 900, -48, 1.57, 96),
    (5, 'B', 'boron', '[He]2s^{2}2p^{1}', 801, 27, 2.04, 84),
    (6, 'C', 'carbon', '[He]2s^{2}2p^{2}', 1086, 122, 2.55, 76),
    (7, 'N', 'nitrogen', '[He]2s^{2}2p^{3}', 1402, -7, 3.04, 71),
    (8, 'O', 'oxygen', '[He]2s^{2}2p^{4}', 1314, 141, 3.44, 66),
    (9, 'F', 'fluorine', '[He]2s^{2}2p^{5}', 1681, 328, 3.98, 57),
    (10, 'Ne', 'neon', '[He]2s^{2}2p^{6}', 2081, -116, None, 58),
    (11, 'Na', 'sodium', '[Ne]3s^{1}', 496, 53, 0.93, 166),
    (12, 'Mg', 'magnesium', '[Ne]3s^{2}', 738, -40, 1.31, 141),
    (13, 'Al', 'aluminium', '[Ne]3s^{2}3p^{1}', 578, 42, 1.61, 121),
    (14, 'Si', 'silicon', '[Ne]3s^{2}3p^{2}', 787, 134, 1.90, 111),
    (15, 'P', 'phosphorus', '[Ne]3s^{2}3p^{3}', 1012, 72, 2.19, 107),
    (16, 'S', 'sulfur', '[Ne]3s^{2}3p^{4}', 1000, 200, 2.58, 105),
    (17, 'Cl', 'chlorine', '[Ne]3s^{2}3p^{5}', 1251, 349, 3.16, 102),
    (18, 'Ar', 'argon', '[Ne]3s^{2}3p^{6}', 1521, -96, None, 106),
    (19, 'K', 'potassium', '[Ar]4s^{1}', 419, 48, 0.82, 203),
    (20, 'Ca', 'calcium', '[Ar]4s^{2}', 590, 2, 1.00, 176),
    (21, 'Sc', 'scandium', '[Ar]3d^{1}4s^{2}', 633, 18, 1.36, 170),
    (22, 'Ti', 'titanium', '[Ar]3d^{2}4s^{2}', 659, 8, 1.54, 160),
    (23, 'V', 'vanadium', '[Ar]3d^{3}4s^{2}', 651, 51, 1.63, 153),
    (24, 'Cr', 'chromium', '[Ar]3d^{5}4s^{1}', 653, 65, 1.66, 139),
    (25, 'Mn', 'manganese', '[Ar]3d^{5}4s^{2}', 717, -50, 1.55, 139),
    (26, 'Fe', 'iron', '[Ar]3d^{6}4s^{2}', 762, 15, 1.83, 132),
    (27, 'Co', 'cobalt', '[Ar]3d^{7}4s^{2}', 760, 64, 1.88, 126),
    (28, 'Ni', 'nickel', '[Ar]3d^{8}4s^{2}', 737, 112, 1.91, 124),
    (29, 'Cu', 'copper', '[Ar]3d^{10}4s^{1}', 746, 119, 1.90, 132),
    (30, 'Zn', 'zinc', '[Ar]3d^{10}4s^{2}', 906, -58, 1.65, 122),
    (31, 'Ga', 'gallium', '[Ar]3d^{10}4s^{2}4p^{1}', 579, 41, 1.81, 122),
    (32, 'Ge', 'germanium', '[Ar]3d^{10}4s^{2}4p^{2}', 762, 119, 2.01, 120),
    (33, 'As', 'arsenic', '[Ar]3d^{10}4s^{2}4p^{3}', 947, 78, 2.18, 119),
    (34, 'Se', 'selenium', '[Ar]3d^{10}4s^{2}4p^{4}', 941, 195, 2.55, 120),
    (35, 'Br', 'bromine', '[Ar]3d^{10}4s^{2}4p^{5}', 1140, 325, 2.96, 120),
    (36, 'Kr', 'krypton', '[Ar]3d^{10}4s^{2}4p^{6}', 1351, -96, None, 116),
    (37, 'Rb', 'rubidium', '[Kr]5s^{1}', 403, 47, 0.82, 220),
    (38, 'Sr', 'strontium', '[Kr]5s^{2}', 549, 5, 0.95, 195),
    (47, 'Ag', 'silver', '[Kr]4d^{10}5s^{1}', 731, 126, 1.93, 145),
    (53, 'I', 'iodine', '[Kr]4d^{10}5s^{2}5p^{5}', 1008, 295, 2.66, 139),
    (55, 'Cs', 'caesium', '[Xe]6s^{1}', 376, 46, 0.79, 244),
    (56, 'Ba', 'barium', '[Xe]6s^{2}', 503, 14, 0.89, 215),
    (79, 'Au', 'gold', '[Xe]4f^{14}5d^{10}6s^{1}', 890, 223, 2.54, 136),
]
BY = {e[1]: e for e in EL}

# 3d metal ions: symbol, charge, d count
DIONS = [('Sc', 3, 0), ('Ti', 4, 0), ('Ti', 3, 1), ('V', 3, 2), ('V', 2, 3), ('Cr', 3, 3), ('Cr', 2, 4), ('Mn', 3, 4),
         ('Mn', 2, 5), ('Fe', 3, 5), ('Fe', 2, 6), ('Co', 3, 6), ('Co', 2, 7), ('Ni', 2, 8), ('Cu', 2, 9), ('Cu', 1, 10),
         ('Zn', 2, 10), ('Pd', 2, 8), ('Pt', 2, 8), ('Pt', 4, 6), ('Rh', 3, 6), ('Ru', 2, 6), ('Ir', 3, 6), ('Ag', 1, 10),
         ('Mo', 3, 3), ('W', 6, 0), ('Nb', 5, 0), ('Os', 2, 6)]
GROUP = {'Sc': 3, 'Ti': 4, 'V': 5, 'Cr': 6, 'Mn': 7, 'Fe': 8, 'Co': 9, 'Ni': 10, 'Cu': 11, 'Zn': 12,
         'Y': 3, 'Zr': 4, 'Nb': 5, 'Mo': 6, 'Tc': 7, 'Ru': 8, 'Rh': 9, 'Pd': 10, 'Ag': 11, 'Cd': 12,
         'Hf': 4, 'Ta': 5, 'W': 6, 'Re': 7, 'Os': 8, 'Ir': 9, 'Pt': 10, 'Au': 11, 'Hg': 12}
MNAME = {'Sc': 'scandium', 'Ti': 'titanium', 'V': 'vanadium', 'Cr': 'chromium', 'Mn': 'manganese', 'Fe': 'iron', 'Co': 'cobalt',
         'Ni': 'nickel', 'Cu': 'copper', 'Zn': 'zinc', 'Pd': 'palladium', 'Pt': 'platinum', 'Rh': 'rhodium', 'Ru': 'ruthenium',
         'Ir': 'iridium', 'Ag': 'silver', 'Mo': 'molybdenum', 'W': 'tungsten', 'Nb': 'niobium', 'Os': 'osmium', 'Au': 'gold', 'Hg': 'mercury'}

# ligands: formula (display), charge, denticity, name in a complex, field strength rank (1 weakest)
LIGANDS = [('H_{2}O', 0, 1, 'aqua', 8), ('NH_{3}', 0, 1, 'ammine', 11), ('CO', 0, 1, 'carbonyl', 16), ('CN^{−}', -1, 1, 'cyanido', 15),
           ('Cl^{−}', -1, 1, 'chlorido', 5), ('Br^{−}', -1, 1, 'bromido', 2), ('I^{−}', -1, 1, 'iodido', 1), ('F^{−}', -1, 1, 'fluorido', 6),
           ('OH^{−}', -1, 1, 'hydroxido', 7), ('NO_{2}^{−}', -1, 1, 'nitrito-κN', 14), ('SCN^{−}', -1, 1, 'thiocyanato-κS', 4),
           ('en', 0, 2, 'ethylenediamine', 12), ('ox^{2−}', -2, 2, 'oxalato', 9), ('bpy', 0, 2, 'bipyridine', 13),
           ('py', 0, 1, 'pyridine', 10), ('PPh_{3}', 0, 1, 'triphenylphosphane', 12), ('EDTA^{4−}', -4, 6, 'edta', 10)]
