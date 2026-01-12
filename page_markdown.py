# -*- coding: utf-8 -*-
"""
Created on Sun Jan 11 13:58:35 2026

@author: ARISTA
"""

# gen_markdown.py
from trier import lire_dump

def export_markdown(chemin_dump, chemin_md):
    data = lire_dump(chemin_dump)

    with open(chemin_md, "w", encoding="utf-8") as f:
        # Titre
        f.write("# Analyse du trafic réseau\n\n")
        f.write(f"- Fichier source : `{chemin_dump}`\n")
        f.write(f"- Nombre d'entrées : **{len(data)}**\n\n")

        # Tableau Markdown
        f.write("## Résumé des paquets\n\n")
        f.write("| Timestamp | Source | Destination | Protocole |\n")
        f.write("|-----------|--------|-------------|-----------|\n")

        for pkt in data[:50]:  # par ex. limiter à 50 lignes pour l'affichage
            f.write(f"| {pkt['timestamp']} | {pkt['src']} | {pkt['dst']} | {pkt['proto']} |\n")

if __name__ == "__main__":
    export_markdown("DumpFile.txt", "rapport.md")
   


