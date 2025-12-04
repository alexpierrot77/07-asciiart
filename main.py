"""
encoder une chaine de caractères par une liste de tuples
"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en 
    argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    char_list = [s[0]]
    occ_list = [1]
    n = len(s)
    k = 1
    while k < n :
        if s[k] == s[k-1]:
            occ_list[-1] += 1
        else :
            char_list.append(s[k])
            occ_list.append(1)
        k += 1
    return list(zip(char_list,occ_list))


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # cas de base
    if len(s) == 0:
        return []
    # recherche nombre de caractères identiques au premier
    premier = s[0]
    k = 1
    n = len(s)
    while k < n and s[k] == premier:
        k += 1
    nb_occ = k
    reste = s[k:]
    #appel récursif
    return [(premier,nb_occ)] + artcode_r(reste)

#### Fonction principale
def main():
    """
    Docstring pour main
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
