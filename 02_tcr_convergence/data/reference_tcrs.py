"""
Small reference and background TCR sets used by the convergence demo.

Format: (CDR3beta amino acid, TRBV gene, TRBJ gene).
"""

# SIINFEKL-reactive examples used as the reference set.
SIINFEKL_REFERENCE_TCRS = [
    # OT-I canonical and near-canonical
    ("CASSRANYEQYF",      "TRBV12-1*01", "TRBJ2-7*01"),
    ("CASSRANYEQYY",      "TRBV12-1*01", "TRBJ2-7*01"),
    ("CASSRDNYAEQFF",     "TRBV12-1*01", "TRBJ2-1*01"),
    ("CASSRDRGSYEQYF",    "TRBV12-1*01", "TRBJ2-7*01"),
    # Diversified polyclonal SIINFEKL-reactive CDR3β
    ("CASSLGQGADTQYF",    "TRBV13-2*01", "TRBJ2-5*01"),
    ("CASSLGTGGYAEQFF",   "TRBV13-1*01", "TRBJ2-1*01"),
    ("CASSLGGANTEVFF",    "TRBV13-2*01", "TRBJ1-1*01"),
    ("CASSLGQANSDYTF",    "TRBV13-3*01", "TRBJ1-2*01"),
    ("CASSDGTGGNTLYF",    "TRBV5*01",    "TRBJ1-3*01"),
    ("CASSDRDRGNTLYF",    "TRBV5*01",    "TRBJ1-3*01"),
    ("CASSPQGANSDYTF",    "TRBV19*01",   "TRBJ1-2*01"),
    ("CASSPGGYAEQFF",     "TRBV19*01",   "TRBJ2-1*01"),
    ("CASSPDSGNTLYF",     "TRBV19*01",   "TRBJ1-3*01"),
    ("CASSLGGGNTEVFF",    "TRBV13-1*01", "TRBJ1-1*01"),
    ("CASSRTGGNTLYF",     "TRBV12-2*01", "TRBJ1-3*01"),
    ("CASSRSGGANTEVFF",   "TRBV12-2*01", "TRBJ1-1*01"),
    ("CASSLDWGAETLYF",    "TRBV13-2*01", "TRBJ2-3*01"),
    ("CASSPGQGADTQYF",    "TRBV19*01",   "TRBJ2-5*01"),
    ("CASSLGRANTEVFF",    "TRBV13-1*01", "TRBJ1-1*01"),
    ("CASSDRGANSDYTF",    "TRBV5*01",    "TRBJ1-2*01"),
]

# Unrelated mouse TCRbeta sequences used as background.
BACKGROUND_TCRS = [
    ("CASSQEADYAEQFF",    "TRBV2*01",    "TRBJ2-1*01"),
    ("CASSQDRGYTGQLYF",   "TRBV2*01",    "TRBJ2-2*01"),
    ("CASSQVNTEVFF",      "TRBV2*01",    "TRBJ1-1*01"),
    ("CASGDTEVFF",        "TRBV4*01",    "TRBJ1-1*01"),
    ("CASGDYAEQFF",       "TRBV4*01",    "TRBJ2-1*01"),
    ("CASSFGSYEQYF",      "TRBV3*01",    "TRBJ2-7*01"),
    ("CASSFGANERLFF",     "TRBV3*01",    "TRBJ1-4*01"),
    ("CASSYGNTLYF",       "TRBV17*01",   "TRBJ1-3*01"),
    ("CASSYDTGQLYF",      "TRBV17*01",   "TRBJ2-2*01"),
    ("CASSETGGQDTQYF",    "TRBV31*01",   "TRBJ2-5*01"),
    ("CASSETGNERLFF",     "TRBV31*01",   "TRBJ1-4*01"),
    ("CASTGDANTGQLYF",    "TRBV16*01",   "TRBJ2-2*01"),
    ("CASTGDAEQFF",       "TRBV16*01",   "TRBJ2-1*01"),
    ("CASSPGNTGQLYF",     "TRBV26*01",   "TRBJ2-2*01"),
    ("CASSPGTEVFF",       "TRBV26*01",   "TRBJ1-1*01"),
    ("CASGGDSGNTLYF",     "TRBV4*01",    "TRBJ1-3*01"),
    ("CASSYNQDTQYF",      "TRBV17*01",   "TRBJ2-5*01"),
    ("CASSQDNERLFF",      "TRBV2*01",    "TRBJ1-4*01"),
    ("CASSFGNSDYTF",      "TRBV3*01",    "TRBJ1-2*01"),
    ("CASTGDSGNTLYF",     "TRBV16*01",   "TRBJ1-3*01"),
]
