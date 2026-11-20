import sys
from rdkit import Chem
from rdkit.Chem import Draw

smiles = sys.argv[1]

mol = Chem.MolFromSmiles(smiles)

if mol is None:
    print("Invalid SMILES")
    sys.exit(1)

image = Draw.MolToImage(mol, size=(500, 350))

image.save("molecule.png")