# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 18:28:21 2026

@author: ARISTA
"""

import csv

def lire_dump(chemin_fichier):
    """
    Lit le fichier de dump texte et renvoie une liste de dictionnaires.
    Chaque dict représente un paquet avec les clés :
    - timestamp
    - src
    - dst
    - flags
    - proto
    """
    data = []

    with open(chemin_fichier, "r", encoding="utf-8", errors="ignore") as fin:
        for line in fin:
            if " IP " not in line:
                continue

            parts = line.strip().split()

            # time = 2e champ (à adapter si besoin)
            time = parts[1]

            # src = tout ce qu'il y a entre "IP" et ">"
            try:
                ip_index = parts.index("IP")
            except ValueError:
                continue

            src = parts[ip_index + 1]          # ex: BP-Linux8.40684
            dst = parts[ip_index + 3]          # ex: mauves.univ-st-etienne.fr.https

            # flags = champ juste après dst (à adapter selon ton code)
            flags = parts[ip_index + 4] if len(parts) > ip_index + 4 else ""

            data.append({
                "timestamp": time,
                "src": src,
                "dst": dst,
                "flags": flags,
                "proto": "IP",
            })

    return data

def export_csv_generique(chemin_dump, chemin_csv):
    """Lit un dump texte et écrit un CSV avec les clés de lire_dump comme colonnes."""
    data = lire_dump(chemin_dump)

    if not data:
        print("Aucune donnée à écrire.")
        return

    # Les colonnes sont déterminées automatiquement à partir des clés du 1er dict
    fieldnames = list(data[0].keys())

    with open(chemin_csv, "w", newline="", encoding="utf-8") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()        # écrit timestamp;src;dst;flags;proto [web:66][web:106]
        writer.writerows(data)      # écrit toutes les lignes

    print("Fichier CSV généré :", chemin_csv)





input_path = "DumpFile.txt"
output_path = "resultats.csv"

with open(input_path, "r", encoding="utf-8", errors="ignore") as fin, \
     open(output_path, "w", newline="", encoding="utf-8") as fout:

    writer = csv.writer(fout, delimiter=';')
    writer.writerow(["time", "src", "dst", "flags", "length"])

    for line in fin:
        if " IP " not in line:
            continue

        # Exemple de ligne :
        # 506752 15:34:50.942523 IP www.aggloroanne.fr.https > BP-Linux8.53324: Flags [.] , ... length 1448
        parts = line.strip().split()

        # time = 2e champ (15:34:50.942523)
        time = parts[1]

        # src = tout ce qu'il y a entre "IP" et ">"
        try:
            ip_index = parts.index("IP")
        except ValueError:
            continue

        # reconstruire src et dst (on enlève les ":" éventuels)
        # src est juste après "IP"
        src = parts[ip_index + 1]

        # dst est le mot après ">"
        try:
            chevron_index = parts.index(">")
            dst = parts[chevron_index + 1].rstrip(":")
        except ValueError:
            dst = ""

        # flags : ce qui est entre "Flags" et "," juste après
        flags = ""
        if "Flags" in parts:
            f_index = parts.index("Flags")
            if f_index + 1 < len(parts):
                flags = parts[f_index + 1]  # ex: "[.]"

        # length : le nombre après le mot "length"
        length = ""
        if "length" in parts:
            l_index = parts.index("length")
            if l_index + 1 < len(parts):
                length = parts[l_index + 1]

        writer.writerow([time, src, dst, flags, length])

print("Fichier CSV généré :", output_path)
