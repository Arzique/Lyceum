"""Shared VSEPR / shape data for the Inorganic Chemistry course.

Each row: formula, name, bonding domains, lone pairs on the central atom,
hybridization, electron-domain geometry, molecular shape, bond angle note,
polar?, point group.  A multiple bond counts as one domain.
"""

# formula, name, bp, lp, hybrid, egeom, shape, angle, polar, point group
SP = [
    ('BeCl_{2}', 'beryllium chloride', 2, 0, 'sp', 'linear', 'linear', '180°', False, 'D_{∞h}'),
    ('CO_{2}', 'carbon dioxide', 2, 0, 'sp', 'linear', 'linear', '180°', False, 'D_{∞h}'),
    ('CS_{2}', 'carbon disulfide', 2, 0, 'sp', 'linear', 'linear', '180°', False, 'D_{∞h}'),
    ('HCN', 'hydrogen cyanide', 2, 0, 'sp', 'linear', 'linear', '180°', True, 'C_{∞v}'),
    ('N_{2}O', 'dinitrogen monoxide', 2, 0, 'sp', 'linear', 'linear', '180°', True, 'C_{∞v}'),
    ('BF_{3}', 'boron trifluoride', 3, 0, 'sp^{2}', 'trigonal planar', 'trigonal planar', '120°', False, 'D_{3h}'),
    ('BCl_{3}', 'boron trichloride', 3, 0, 'sp^{2}', 'trigonal planar', 'trigonal planar', '120°', False, 'D_{3h}'),
    ('SO_{3}', 'sulfur trioxide', 3, 0, 'sp^{2}', 'trigonal planar', 'trigonal planar', '120°', False, 'D_{3h}'),
    ('CO_{3}^{2−}', 'carbonate', 3, 0, 'sp^{2}', 'trigonal planar', 'trigonal planar', '120°', False, 'D_{3h}'),
    ('NO_{3}^{−}', 'nitrate', 3, 0, 'sp^{2}', 'trigonal planar', 'trigonal planar', '120°', False, 'D_{3h}'),
    ('CH_{4}', 'methane', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('CCl_{4}', 'tetrachloromethane', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('SiF_{4}', 'silicon tetrafluoride', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('SO_{4}^{2−}', 'sulfate', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('PO_{4}^{3−}', 'phosphate', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('ClO_{4}^{−}', 'perchlorate', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('NH_{4}^{+}', 'ammonium', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('XeO_{4}', 'xenon tetroxide', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', '109.5°', False, 'T_{d}'),
    ('POCl_{3}', 'phosphoryl chloride', 4, 0, 'sp^{3}', 'tetrahedral', 'tetrahedral', 'near 109.5°', True, 'C_{3v}'),
    ('SOCl_{2}', 'thionyl chloride', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', 'under 109.5°', True, 'C_{s}'),
    ('PCl_{5}', 'phosphorus pentachloride', 5, 0, 'sp^{3}d', 'trigonal bipyramidal', 'trigonal bipyramidal', '90° and 120°', False, 'D_{3h}'),
    ('PF_{5}', 'phosphorus pentafluoride', 5, 0, 'sp^{3}d', 'trigonal bipyramidal', 'trigonal bipyramidal', '90° and 120°', False, 'D_{3h}'),
    ('AsF_{5}', 'arsenic pentafluoride', 5, 0, 'sp^{3}d', 'trigonal bipyramidal', 'trigonal bipyramidal', '90° and 120°', False, 'D_{3h}'),
    ('SF_{6}', 'sulfur hexafluoride', 6, 0, 'sp^{3}d^{2}', 'octahedral', 'octahedral', '90°', False, 'O_{h}'),
    ('SeF_{6}', 'selenium hexafluoride', 6, 0, 'sp^{3}d^{2}', 'octahedral', 'octahedral', '90°', False, 'O_{h}'),
    ('PF_{6}^{−}', 'hexafluorophosphate', 6, 0, 'sp^{3}d^{2}', 'octahedral', 'octahedral', '90°', False, 'O_{h}'),
    ('NH_{3}', 'ammonia', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '107°', True, 'C_{3v}'),
    ('NF_{3}', 'nitrogen trifluoride', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '102°', True, 'C_{3v}'),
    ('PCl_{3}', 'phosphorus trichloride', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '100°', True, 'C_{3v}'),
    ('PH_{3}', 'phosphine', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '93.5°', True, 'C_{3v}'),
    ('H_{3}O^{+}', 'hydronium', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '110°', True, 'C_{3v}'),
    ('ClO_{3}^{−}', 'chlorate', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', 'under 109.5°', True, 'C_{3v}'),
    ('XeO_{3}', 'xenon trioxide', 3, 1, 'sp^{3}', 'tetrahedral', 'trigonal pyramidal', '103°', True, 'C_{3v}'),
    ('H_{2}O', 'water', 2, 2, 'sp^{3}', 'tetrahedral', 'bent', '104.5°', True, 'C_{2v}'),
    ('H_{2}S', 'hydrogen sulfide', 2, 2, 'sp^{3}', 'tetrahedral', 'bent', '92°', True, 'C_{2v}'),
    ('OF_{2}', 'oxygen difluoride', 2, 2, 'sp^{3}', 'tetrahedral', 'bent', '103°', True, 'C_{2v}'),
    ('ClO_{2}^{−}', 'chlorite', 2, 2, 'sp^{3}', 'tetrahedral', 'bent', 'about 111°', True, 'C_{2v}'),
    ('SCl_{2}', 'sulfur dichloride', 2, 2, 'sp^{3}', 'tetrahedral', 'bent', '103°', True, 'C_{2v}'),
    ('SO_{2}', 'sulfur dioxide', 2, 1, 'sp^{2}', 'trigonal planar', 'bent', '119°', True, 'C_{2v}'),
    ('O_{3}', 'ozone', 2, 1, 'sp^{2}', 'trigonal planar', 'bent', '117°', True, 'C_{2v}'),
    ('NO_{2}^{−}', 'nitrite', 2, 1, 'sp^{2}', 'trigonal planar', 'bent', '115°', True, 'C_{2v}'),
    ('SnCl_{2}', 'tin(II) chloride', 2, 1, 'sp^{2}', 'trigonal planar', 'bent', '95°', True, 'C_{2v}'),
    ('SF_{4}', 'sulfur tetrafluoride', 4, 1, 'sp^{3}d', 'trigonal bipyramidal', 'seesaw', '102° and 173°', True, 'C_{2v}'),
    ('SeF_{4}', 'selenium tetrafluoride', 4, 1, 'sp^{3}d', 'trigonal bipyramidal', 'seesaw', 'under 90° and 120°', True, 'C_{2v}'),
    ('TeCl_{4}', 'tellurium tetrachloride', 4, 1, 'sp^{3}d', 'trigonal bipyramidal', 'seesaw', 'under 90° and 120°', True, 'C_{2v}'),
    ('ClF_{3}', 'chlorine trifluoride', 3, 2, 'sp^{3}d', 'trigonal bipyramidal', 'T-shaped', '87.5°', True, 'C_{2v}'),
    ('BrF_{3}', 'bromine trifluoride', 3, 2, 'sp^{3}d', 'trigonal bipyramidal', 'T-shaped', '86°', True, 'C_{2v}'),
    ('XeF_{2}', 'xenon difluoride', 2, 3, 'sp^{3}d', 'trigonal bipyramidal', 'linear', '180°', False, 'D_{∞h}'),
    ('I_{3}^{−}', 'triiodide', 2, 3, 'sp^{3}d', 'trigonal bipyramidal', 'linear', '180°', False, 'D_{∞h}'),
    ('ICl_{2}^{−}', 'dichloroiodate', 2, 3, 'sp^{3}d', 'trigonal bipyramidal', 'linear', '180°', False, 'D_{∞h}'),
    ('BrF_{5}', 'bromine pentafluoride', 5, 1, 'sp^{3}d^{2}', 'octahedral', 'square pyramidal', '85°', True, 'C_{4v}'),
    ('ClF_{5}', 'chlorine pentafluoride', 5, 1, 'sp^{3}d^{2}', 'octahedral', 'square pyramidal', 'under 90°', True, 'C_{4v}'),
    ('XeOF_{4}', 'xenon oxytetrafluoride', 5, 1, 'sp^{3}d^{2}', 'octahedral', 'square pyramidal', 'under 90°', True, 'C_{4v}'),
    ('XeF_{4}', 'xenon tetrafluoride', 4, 2, 'sp^{3}d^{2}', 'octahedral', 'square planar', '90°', False, 'D_{4h}'),
    ('ICl_{4}^{−}', 'tetrachloroiodate', 4, 2, 'sp^{3}d^{2}', 'octahedral', 'square planar', '90°', False, 'D_{4h}'),
    ('IF_{7}', 'iodine heptafluoride', 7, 0, 'sp^{3}d^{3}', 'pentagonal bipyramidal', 'pentagonal bipyramidal', '72° and 90°', False, 'D_{5h}'),
]

SHAPES = ['linear', 'bent', 'trigonal planar', 'trigonal pyramidal', 'tetrahedral', 'seesaw', 'T-shaped',
          'square planar', 'square pyramidal', 'trigonal bipyramidal', 'octahedral', 'pentagonal bipyramidal']
EGEOM = ['linear', 'trigonal planar', 'tetrahedral', 'trigonal bipyramidal', 'octahedral', 'pentagonal bipyramidal']
HYB = ['sp', 'sp^{2}', 'sp^{3}', 'sp^{3}d', 'sp^{3}d^{2}', 'sp^{3}d^{3}']
BY = {r[0]: r for r in SP}

def sn(r):
    """steric number = bonding domains + lone pairs"""
    return r[2] + r[3]
