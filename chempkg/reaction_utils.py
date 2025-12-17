"""vérifie la validité d'une réaction et calcule sa vitesse."""
import math
import matplotlib.pyplot as plt
import numpy as np
from .mol import Molecule



def valid_reaction(reactives: list[tuple[Molecule, int]], products: list[tuple[Molecule, int]]):
    """
    reactives : correspond aux réactifs de  la réaction, avec leur nombres associés
    products : correspond aux produits de la réactions, avec leur nombres associés
    renvoie True si la réaction est possible et False sinon
    """
    nb_atomes_reac = 0
    nb_atomes_prod = 0
    for molecule, facteur in reactives:
        decompo = molecule.atoms
        for clé in decompo:
            nb_atomes_reac += decompo[clé]*facteur
    for molecule, facteur in products:
        decompo = molecule.atoms
        for clé in decompo:
            nb_atomes_prod += decompo[clé]*facteur
    return bool(nb_atomes_reac == nb_atomes_prod)


def kinetic_decomp(a0: float, k: float, t: float, steps: int = 10, figure_path: str = None):
    """renvoie un np.array contenant [A](t) aux différents temps,
    et renvoie une figure de l'évolution de [A](t) en fonction du temps"""
    temps = np.linspace(0, t, steps)
    concentration = []

    for i in temps:
        formule = a0 * math.exp(-k*i)
        concentration.append(formule)
        #vitesse = -k*formule
    concentration = np.array(concentration)
    plt.clf()
    plt.plot(temps, concentration, '-b')
    plt.ylabel("[A](t) en mol.L-1")
    plt.xlabel("temps en secondes")
    plt.title("Evolution de [A](t)")

    if figure_path is not None:
        plt.savefig(figure_path)

    return concentration

# h2, o2, h2o = Molecule("H2"), Molecule("O2"), Molecule("H2O")
# print(valid_reaction(reactives=[(h2, 2), (o2, 1)], products=[(h2o, 2)]))


if __name__ == "__main__":
    a_t = kinetic_decomp(a0=0.1, k=0.5, t=5, steps=10)
    print(len(a_t))
    print(a_t)
    a_t = kinetic_decomp(a0=0.1, k=0.5, t=5, steps=10, figure_path="test.png")
    plt.show()
