"""
Module atom.py
Gère la définition et les propriétés des atomes chimiques.
"""


class Atom:
    """représente un atome chimique et ses propriétés"""
    def __init__(self, name: str, num_electron: int, weight: float):
        """
        Args:
        name (str) : nom de l'atome.
        num_electron (int) : nombre d'électrons dans l'atome.
        weight (float) : masse de l'atome.
        """
        self.name = name
        self.num_electron = num_electron
        self.weight = weight

    @property
    def elec_config(self):
        """
        renvoie la configuration électronique de l'atome, d'après la règle de Klechkowski.
        """
        # n est le numéro de la couche
        # l est le numéro de l'orbitale, l<=n

        lettres = {0: "s",
                   1: "p",
                   2: "d",
                   3: "f"}

        sorted_orbitales = [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (4, 0), (3, 2),
                            (4, 1), (5, 0), (4, 2), (5, 1), (6, 0), (4, 3), (5, 2),
                            (6, 1), (7, 0), (5, 3), (6, 2), (7, 1)]

        configuration = []
        configuration_lettres = []
        reste = self.num_electron
        i = 0
        while reste > 0:
            n, l = sorted_orbitales[i]
            capacite = 2 * (2 * l + 1)  # capacité maximale d'une sous-couche
            elec_a_placer = min(capacite, reste)
            configuration.append((n, l))
            configuration_lettres.append(f"{n}{lettres[l]}{elec_a_placer}")
            reste -= elec_a_placer
            i = i+1
        return tuple(configuration_lettres)

    def __repr__(self):
        """renvoie tous les attributs de l'atome"""
        return (f"{self.name} ({self.num_electron}, {self.weight})")

    def __str__(self):
        """renvoie le symbole de l'atome"""
        return (f"{self.name} ({self.num_electron}, {self.weight})")

    def __eq__(self, other):
        """vérifie si deux atomes sont identiques ou non"""
        return (self.name == other.name and
            self.num_electron == other.num_electron and
                self.weight == other.weight)

    def __hash__(self):
        return hash((self.name, self.num_electron, self.weight))

# pylint: disable=invalid-name
O = Atom("O", 8, 16)
C = Atom("C", 6, 12)
H = Atom("H", 1, 1)
N = Atom("N", 7, 14)
Ca = Atom("Ca", 20, 40)
P = Atom("P", 15, 31)
K = Atom("K", 19, 39)
S = Atom("S", 16, 32)
Na = Atom("Na", 11, 23)
Cl = Atom("Cl", 17, 35.5)
Fe = Atom("Fe", 26, 56)
I = Atom("I", 53, 127)
F = Atom("F", 9, 19)
Co = Atom("Co", 27, 59)
Mo = Atom("Mo", 42, 96)

if __name__ == "__main__":
    carbone = Atom("C", 6, 12)
    # print(atom.elec_config())
    # print(carbone)
    oxygene = Atom("O", 8, 16)
    print(carbone == oxygene)
