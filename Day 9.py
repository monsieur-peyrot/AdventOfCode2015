import itertools
fichier = open('input.txt','r')
msg = fichier.readlines()

class Graphe():
    """Graphe implémenté à l'aide d'un dictionnaire
    var = Graphe()      : crée un graphe vide
    var = Graphe(dict)  : crée un graphe à partir du dictionnaire 'dict'
    Les clefs du dictionnaires correspondent aux différents noeuds du graphe
    Les valeurs correspondent aux arêtes (noeud d'arrivée et poids)
    Exemple :
    {'A': [('M', 65), ('R', 90), ('T', 80)],
     'G': [('L', 70)],
     'L': [('G', 70), ('P', 230), ('T', 260)],
     'M': [('A', 65), ('P', 95), ('R', 90), ('T', 55)],
     'P': [('L', 230), ('M', 95), ('T', 130)],
     'R': [('A', 90), ('M', 90)],
     'T': [('A', 80), ('L', 260), ('M', 55), ('P', 130)]}
    """
    def __init__(self, noeuds = None):
        """Initialisation avec un graphe vide
        __noeuds est un dictionnaire
        - clé = Valeur du noeud (chaine, entier)
        - valeur = liste d'aretes (clé, poids)"""
        if noeuds is None:
            self.__noeuds = dict()
        else:
            self.__noeuds = noeuds

    def ajouter_noeud(self, noeud):
        """Ajoute un nouveau noeud au graphe"""
        if not noeud in self.__noeuds:
            self.__noeuds[noeud] = []

    def ajouter_arete(self, noeud1, noeud2, poids=1):
        """Ajoute une arête au graphe
        si poids n'est pas renseigné, il prendra la valeur 1
        si les noeuds n'existent pas encore, ils sont créés"""
        # On s'assure que les arètes existent
        self.ajouter_noeud(noeud1)
        self.ajouter_noeud(noeud2)
        # On crée la connexion noeud1 -> noeud2
        self.__noeuds[noeud1].append((noeud2, poids))

    def liste_noeuds(self):
        """Renvoie la liste des noeuds"""
        noeuds = list(self.__noeuds.keys())
        noeuds.sort()
        return noeuds

    def voisins(self, noeud):
        """Renvoie la liste des noeuds voisins de 'noeud'"""
        if noeud in self.liste_noeuds():
            return [i[0] for i in self.__noeuds[noeud]]
        else:
            return []

    def arete(self,noeud1, noeud2):
        """Renvoie le poids de l'arete noeud1->noeud2 ou 0 si pas d'arête"""
        if noeud2 not in self.voisins(noeud1):
            return 0
        for i in self.__noeuds[noeud1]:
            if i[0] == noeud2:
                return i[1]

    def parcours_en_largeur(self, noeud):
        """Parcours en largeur du graphe à partir du noeud précisé en argument"""
        if not(noeud in self.__noeuds.keys()):
            return None
        F = [noeud]
        resultat = []
        while len(F) != 0:
            S = F[0]
            for voisin in self.voisins(S):
                if not(voisin in resultat) and not(voisin in F):
                    F.append(voisin)
            resultat.append(F.pop(0))
        return resultat

    def parcours_en_profondeur(self, noeud):
        """Parcours en largeur du graphe à partir du noeud précisé en argument"""
        if not(noeud in self.__noeuds.keys()):
            return None
        P = [noeud]
        resultat = []
        while len(P) != 0:
            S = P.pop()
            resultat.append(S)
            for voisin in self.voisins(S):
                if not(voisin in resultat) and not(voisin in P):
                    P.append(voisin)
        return resultat

    def cherche_chemin(self, depart,arrivee):
        """Recherche d'un chemin dans un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        pile = [(depart, [depart])]
        chemin = []
        while len(pile) != 0:
            noeud, chemin = pile.pop()
            liste_nouveaux_noeuds_voisins = [voisin for voisin in self.voisins(noeud) if not(voisin in chemin)]
            for voisin in liste_nouveaux_noeuds_voisins:
                if voisin == arrivee:
                    return chemin + [arrivee]
                pile.append((voisin, chemin + [voisin]))
        return None

    def cherche_tous_chemins(self, depart,arrivee):
        """Recherche tous les chemins dans un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        chemins = []
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        pile = [(depart, [depart])]
        chemin = []
        while len(pile) != 0:
            noeud, chemin = pile.pop()
            liste_nouveaux_noeuds_voisins = [voisin for voisin in self.voisins(noeud) if not(voisin in chemin)]
            for voisin in liste_nouveaux_noeuds_voisins:
                if voisin == arrivee:
                    chemins.append(chemin + [arrivee])
                pile.append((voisin, chemin + [voisin]))
        return chemins

    def longueur_chemin(self, chemin):
        """Donne la longueur (=somme des poids des arêtes rencontrées) d'un chemin donné en argument
        sous forme de liste. Si les poids sont tous égaux à 1, la longueur correspond au nombre
        d'arêtes rencontrées en parcourant le chemin."""
        longueur = 0
        premier_point = chemin[0]
        for i in range(1, len(chemin)):
            deuxieme_point = chemin[i]
            longueur = longueur + self.arete(premier_point, deuxieme_point)
            premier_point = deuxieme_point
        return longueur

    def cherche_chemin_optimal(self, depart, arrivee):
        """Recherche le chemin optimal (dans le sens plus petite distance) dans
        un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        chemins = self.cherche_tous_chemins(depart, arrivee)
        chemin_optimal = chemins[0]
        for i in range(1, len(chemins)):
            if self.longueur_chemin(chemins[i]) < self.longueur_chemin(chemin_optimal):
                chemin_optimal = chemins[i]
        return chemin_optimal

    def cherche_cycles(self, noeud):
        """Recherche tous les cycles partant d'un certain sommet dans le graphe"""
        cycles = []
        for voisin in self.voisins(noeud):
            if voisin in self.voisins(noeud):
                chemins = self.cherche_tous_chemins(voisin, noeud)
                for chemin in chemins:
                    if len(chemin) > 2:
                        cycles.append([noeud] + chemin)
        return cycles

    def cherche_tous_cycles(self):
        """Recherche tous les cycles dans le graphe"""
        tous_cycles = []
        for noeud in self.__noeuds.keys():
            cycles = self.cherche_cycles(noeud)
            if cycles != []:
                tous_cycles.append(cycles)
        return tous_cycles

    def voyageur(self):
        noeuds = self.liste_noeuds()
        liste_chemins = []
        permutations = list(itertools.permutations(noeuds))
        for i in range(len(permutations)):
            chemin = []
            for j in range(len(permutations[i])):
                chemin.append(permutations[i][j])
            liste_chemins.append(chemin)
        chemin_optimal = liste_chemins[0]
        distance_minimale = self.longueur_chemin(chemin_optimal)
        for i in range(1, len(liste_chemins)):
            chemin = liste_chemins[i]
            if self.longueur_chemin(chemin) < distance_minimale:
                chemin_optimal = chemin
                distance_minimale = self.longueur_chemin(chemin_optimal)
        return chemin_optimal, len(liste_chemins)

    def voyageur2(self):
        noeuds = self.liste_noeuds()
        liste_chemins = []
        permutations = list(itertools.permutations(noeuds))
        for i in range(len(permutations)):
            chemin = []
            for j in range(len(permutations[i])):
                chemin.append(permutations[i][j])
            liste_chemins.append(chemin)
        chemin_optimal = liste_chemins[0]
        distance_minimale = self.longueur_chemin(chemin_optimal)
        for i in range(1, len(liste_chemins)):
            chemin = liste_chemins[i]
            if self.longueur_chemin(chemin) > distance_minimale:
                chemin_optimal = chemin
                distance_minimale = self.longueur_chemin(chemin_optimal)
        return chemin_optimal, len(liste_chemins)

PN = Graphe()
for ligne in msg:
    ligne = ligne.split()
    PN.ajouter_arete(ligne[0], ligne[2], int(ligne[4]))
    PN.ajouter_arete(ligne[2], ligne[0], int(ligne[4]))

print("1st Part :", PN.longueur_chemin(PN.voyageur()[0]))
print("2nd Part :", PN.longueur_chemin(PN.voyageur2()[0]))
