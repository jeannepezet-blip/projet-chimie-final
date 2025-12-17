"""
Module mol.py
Gère la définition et les proproétés des molécules chimiques.
"""


from .atom import Atom


class Molecule:
    """représente une molécule et ses propriétés."""

    def __init__(self, formula: str):
        """
        Args:
        formula (str) : formule brute de la molécule.
        """
        self.formula = formula
        _ = self.atoms

    @property
    def atoms(self):
        """ atoms (dict(Atom,int)) : dictionnaire des atomes dans la molecule;
        les key sont des Atom et les values des int correspondant à leur nombre
        dans la molecule."""
        elements = {
            "O": (8, 16), "C": (6, 12), "H": (1, 1), "N": (7, 14),
            "Ca": (20, 40), "P": (15, 31), "K": (19, 39), "S": (16, 32),
            "Na": (11, 23), "Cl": (17, 35.5), "Fe": (26, 56), "I": (53, 127),
            "F": (9, 19), "Co": (27, 59), "Mo": (42, 96)
        }

        composition = {}
        i = 0
        n = len(self.formula)

        while i < n:
            symbole = self.formula[i]
            i += 1

            if i < n and self.formula[i].islower():
                symbole += self.formula[i]
                i += 1
            chiffres = ""

            while i < n and self.formula[i].isdigit():
                chiffres += self.formula[i]
                i += 1
            if chiffres == "":
                nombre = 1
            else:
                nombre = int(chiffres)

            if symbole in elements:
                vals = elements[symbole]
                atom_obj = Atom(symbole, vals[0], vals[1])
                composition[atom_obj] = composition.get(atom_obj, 0) + nombre
            else:
                raise ValueError()
        return composition

    @property
    def weight(self):
        """float: masse de la molecule, correspondant à la somme des atomes la composant."""
        masse_totale = 0
        for atom_obj, nombre in self.atoms.items():
            masse_totale += atom_obj.weight * nombre
        return float(masse_totale)

    def __repr__(self):
        return f"{self.formula}"

    def __str__(self):
        return f"{self.formula}"

    def __eq__(self, other):
        return bool(self.formula == other.formula)

    def __hash__(self):
        return hash(self.formula)


if __name__ == "__main__":
    ethanol = Molecule("C2OH6")
    carbon = Atom('C', 6, 12)
    print(ethanol.atoms)
    print(ethanol.atoms.get(carbon.name))
    print(ethanol.weight)
    water = Molecule('H2O')
    print(water.weight)
    print(ethanol == water)
    print(ethanol)
