# Algorithmes de réduction de matrices par élimination de Gauss.
from matrice_io import *


# Exception levée lorsqu'aucune élimination n'est nécessaire.
class seule_ligne(Exception):
    pass


# Réduit une matrice en éliminant les éléments sous chaque pivot.
def Reduction_de_Gauss(matrice: list[int], flag: int = 0) -> list[int]:
    lignes = len(matrice)
    colonnes = len(matrice[0])
    # La réduction n'a de sens que si plusieurs lignes peuvent être comparées.
    if lignes >= 2:
        # Ligne dans laquelle sera placé le prochain pivot.
        ligne_courante = 0
        # Balaye les colonnes de gauche à droite pour construire les pivots successifs.
        for colonne in range(colonnes):
            # Arrête le parcours lorsque toutes les lignes ont reçu un pivot.
            if ligne_courante >= lignes:
                break
            # Recherche une ligne de remplacement lorsque le pivot est nul.
            if matrice[ligne_courante][colonne] == 0:
                trouve = False
                for i in range(ligne_courante + 1, lignes):
                    if matrice[i][colonne] != 0:
                        # L'échange rend le pivot exploitable sans changer l'ensemble des solutions.
                        matrice[ligne_courante], matrice[i] = (
                            matrice[i],
                            matrice[ligne_courante],
                        )
                        if flag == 0:
                            print(f"\nL{ligne_courante+1} ↔ L{i+1}")
                            affichage(matrice)
                        trouve = True
                        break
                    if not trouve:
                        continue
            # Annule les coefficients situés sous le pivot retenu.
            Operations_gauss_affichage(matrice, ligne_courante, colonne, flag)
            ligne_courante += 1
            if flag == 0:
                if ligne_courante < lignes and colonne < colonnes - 1:
                    affichage(matrice)
                    print()
    # Signale explicitement le cas où aucune élimination n'est possible.
    if lignes == 1:
        raise seule_ligne(
            "----> La matrice contient une seule ligne. Aucune élimination n'est nécessaire."
        )


# Réduit une matrice sous forme échelonnée réduite (pivots normalisés à 1,
# coefficients nuls au-dessus et en dessous de chaque pivot).
def Gauss_Jordan(matrice: list[list[float]], flag: int = 0) -> None:
    lignes = len(matrice)
    colonnes = len(matrice[0])
    # Ligne dans laquelle sera placé le prochain pivot.
    ligne_courante = 0
    # Balaye les colonnes de gauche à droite pour construire les pivots successifs.
    for colonne in range(colonnes):
        # Arrête le parcours lorsque toutes les lignes ont reçu un pivot.
        if ligne_courante >= lignes:
            break
        # Recherche une ligne de remplacement lorsque le pivot est nul.
        if matrice[ligne_courante][colonne] == 0:
            trouve = False
            for i in range(ligne_courante + 1, lignes):
                if matrice[i][colonne] != 0:
                    # L'échange rend le pivot exploitable sans changer l'ensemble des solutions.
                    matrice[ligne_courante], matrice[i] = (
                        matrice[i],
                        matrice[ligne_courante],
                    )
                    if flag == 0:
                        print(f"\nL{ligne_courante+1} ↔ L{i+1}")
                        affichage(matrice)
                    trouve = True
                    break
            # Aucun pivot exploitable dans cette colonne : elle est laissée telle quelle.
            if not trouve:
                continue
        pivot = matrice[ligne_courante][colonne]
        # Normalise la ligne du pivot afin que celui-ci vaille exactement 1.
        if pivot != 1:
            if flag == 0:
                print(f"\nL{ligne_courante+1} ← (1/{pivot}) L{ligne_courante+1}")
            for j in range(colonnes):
                matrice[ligne_courante][j] /= pivot
            if flag == 0:
                affichage(matrice)
        # Annule les coefficients situés au-dessus ET en dessous du pivot.
        for i in range(lignes):
            if i != ligne_courante and matrice[i][colonne] != 0:
                facteur = matrice[i][colonne]
                if flag == 0:
                    print(f"\nL{i+1} ← L{i+1} - ({facteur})L{ligne_courante+1}")
                for j in range(colonnes):
                    matrice[i][j] -= facteur * matrice[ligne_courante][j]
                if flag == 0:
                    affichage(matrice)
        ligne_courante += 1


# Exceptions levées lors de l'analyse du système linéaire Ax = b.
class SystemeIncompatible(Exception):
    pass


class SystemeIndetermine(Exception):
    pass


# Résout le système Ax = b par la méthode de Gauss-Jordan sur la matrice augmentée [A|b].
def resolution_systeme(
    matrice: list[list[float]], b: list[list[float]], flag: int = 0
) -> tuple[list[list[float]], list[list[float]]]:
    lignes = len(matrice)
    colonnes = len(matrice[0])
    augmentee = [matrice[i][:] + b[i][:] for i in range(lignes)]
    Gauss_Jordan(augmentee, flag)
    rang_A = 0
    rang_Ab = 0
    for i in range(lignes):
        ligne_A_nulle = all(x == 0 for x in augmentee[i][:colonnes])
        ligne_Ab_nulle = all(x == 0 for x in augmentee[i])
        if not ligne_A_nulle:
            rang_A += 1
        if not ligne_Ab_nulle:
            rang_Ab += 1
    if rang_A < rang_Ab:
        raise SystemeIncompatible(
            "----> Le système n'admet aucune solution (système incompatible)."
        )
    elif rang_A < colonnes:
        raise SystemeIndetermine(
            f"----> Le système admet une infinité de solutions (rg(A) = {rang_A} < n = {colonnes})."
        )
    solution = [[augmentee[i][colonnes]] for i in range(colonnes)]
    return solution, augmentee


def rang(matrice: list[list[float]]) -> int:
    Reduction_de_Gauss(matrice, 1)
    lignes = len(matrice)
    colonnes = len(matrice[0])
    rg = 0
    for i in range(lignes):
        s = 0
        for j in range(colonnes):
            if matrice[i][j] != 0:
                s += 1
        if s != colonnes:
            rg += 1
    return rg