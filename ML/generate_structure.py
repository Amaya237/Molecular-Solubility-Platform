import sys
import os
import hashlib
from rdkit import Chem
from rdkit.Chem import Draw

smiles = sys.argv[1]

mol = Chem.MolFromSmiles(smiles)

if mol is None:
    print("Invalid SMILES")
    sys.exit(1)

# Generate a unique filename from the SMILES
filename = hashlib.md5(smiles.encode()).hexdigest() + ".png"

# Save inside the frontend/images folder
output_dir = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..",
    "frontend",
    "images"
)

os.makedirs(output_dir, exist_ok=True)

image = Draw.MolToImage(mol, size=(500, 350))

output_path = os.path.join(output_dir, filename)
image.save(output_path)

print(filename)