"""
Module d'Analyse de Fichier
===========================

Ce module fournit des outils simples pour extraire des métadonnées de fichiers,
notamment la taille et la date de création, en utilisant la bibliothèque standard Python.
"""

import os
import time
from pathlib import Path
import argparse

def get_size(file: str) -> int:
    """
    Récupère la taille d'un fichier en octets.

    :param file: Le chemin vers le fichier à analyser.
    :type file: str
    :raise FileNotFoundError: Si le fichier spécifié n'existe pas.
    :return: La taille du fichier en octets.
    :rtype: int

    :Example:

    >>> get_size("mon_document.txt")
    1024
    """
    if not os.path.exists(file):
        raise FileNotFoundError(f"{file} n existe pas")

    donnees = os.stat(file)
    return donnees.st_size


def get_creation_date(file: str) -> str:
    """
    Récupère et formate la date de création d'un fichier.

    Cette fonction utilise le temps système (ctime) et le convertit en un format
    lisible (JJ-MM-AAAA HH:MM).

    :param file: Le chemin vers le fichier à analyser.
    :type file: str
    :raise FileNotFoundError: Si le fichier spécifié n'existe pas.
    :return: La date de création formatée.
    :rtype: str

    :Note:
        Sur certains systèmes (comme Linux), 'ctime' peut représenter la dernière 
        modification des métadonnées et non la création réelle.
    """
    if not os.path.exists(file):
        raise FileNotFoundError(f"{file} n existe pas")

    donnees = os.stat(file)
    temps = donnees.st_ctime
    date = time.gmtime(temps)

    return time.strftime("%d-%m-%Y %H:%M", date)

if __name__ == "__main__":
    # Configuration du parseur d'arguments pour l'utilisation en ligne de commande
    parser = argparse.ArgumentParser(description="Afficher les propriétés d’un fichier")
    parser.add_argument("file", type=Path, help="Chemin du fichier à analyser")
    
    args = parser.parse_args()
    file = args.file
    
    if not file.exists():
        parser.error(f"Le fichier {file} n existe pas")
        
    size = get_size(str(file))
    date = get_creation_date(str(file))
    
    print(f"Fichier {file} : taille {size} octets, date de création {date}")