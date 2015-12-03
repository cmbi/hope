# YASARA MACRO - DISORDER
#
# Calculates information that can be used
# to determine if an NMR structure is (largely)
# disordered or not.
#
# The output is stored in disorder.json:
# {
#    "pdb_file": <pdb macro argument>,
#    "n_models": <number of models>,
#    "rmsd_obj": <per-object RMSD from average>,
#    "rmsd_avg": <average RMSD>,
#    "helix": <percentage helix>,
#    "sheet": <percentage sheet>,
#    "turn": <percentage turn>,
#    "coil": <percentage coil>,
#    "helix310": <percentage 3-10 helix>,
#    "helixpi": <percentage pi helix>
# }
#
# Run example:
# yasara -txt disorder.mcr "pdb='2fft'"
#
# Wouter Touw, Dec 2015

OnError Exit

# Load the PDB file provided as a command line argument
LoadPDB (pdb)

# Count models
n_models = CountObj all

# Superpose models properly and then calculate RMSD
rmsd_list() = SupMultiObj All, Method=Theseus, Match=Yes, Flip=No, Unit=Obj

# Secondary structure
ss() = SecStrAll

# JSON
LogAs disorder.json, append=No, Print '{\n  "pdb_file": "(pdb)",\n  "n_models": (n_models),\n  "rmsd_obj": [(rmsd_list)],\n  "rmsd_avg": (mean rmsd_list),\n  "helix": (ss(1)),\n  "sheet": (ss(2)),\n  "turn": (ss(3)),\n  "coil": (ss(4)),\n  "helix310": (ss(5)),\n  "helixpi": (ss(6))\n}'

Exit
