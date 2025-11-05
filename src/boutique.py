#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module principal du TP Boutique.

"""

from utils import afficher_types


def lancer_boutique():
    # I. Variables de base
    nom_boutique = "ChossettZ"
    produit = "chaussettes"
    prix_unitaire = 5.99
    quantite_stock = 20
    tva = 0.20
    compte_client = 100.0
    compte_boutique = 0.0

    # II. Présentation
    print("Bienvenue dans la boutique", nom_boutique)
    print(f"On vend des {produit} à {prix_unitaire}€ TTC.")
    print(f"TVA: {tva}, stock: {quantite_stock}")
    print(f"Compte client: {compte_client}€, compte boutique: {compte_boutique}€")
    print()

    # III. Calculs HT/TTC
    prix_ht_unitaire = prix_unitaire / (1 + tva)
    prix_ttc_unitaire = prix_unitaire
    print(f"Prix HT unitaire: {prix_ht_unitaire:.2f}€")
    print(f"Prix TTC unitaire: {prix_ttc_unitaire:.2f}€")

    # IV. Saisie utilisateur
    rep = input("\nCombien de paires voulez-vous acheter ? ")

    # V. Convertir et vérifier
    try:
        qte = int(rep)
    except ValueError:
        print("Erreur: entrez un entier valide. Fin du programme.")
        afficher_types({
            "nom_boutique": nom_boutique,
            "produit": produit,
            "prix_unitaire": prix_unitaire,
            "quantite_stock": quantite_stock,
            "tva": tva,
            "compte_client": compte_client,
            "compte_boutique": compte_boutique
        })
        return

    if qte < 0:
        print("La quantité doit être positive. Fin du programme.")
        afficher_types({"qte": qte, "quantite_stock": quantite_stock})
        return

    if qte > quantite_stock:
        print(f"Pas assez de stock (dispo: {quantite_stock}). Fin du programme.")
        afficher_types({"qte": qte, "quantite_stock": quantite_stock})
        return

    # VI. Calculs montants et mises à jour
    montant_ttc = round(prix_ttc_unitaire * qte, 2)
    montant_ht = round(montant_ttc / (1 + tva), 2)
    montant_tva = round(montant_ttc - montant_ht, 2)

    quantite_stock_restante = quantite_stock - qte
    compte_client -= montant_ttc
    compte_boutique += montant_ttc

    print("\n--- RÉCAP ---")
    print(f"Achat de {qte} {produit}.")
    print(f"Montant HT: {montant_ht:.2f}€ | TVA: {montant_tva:.2f}€ | TTC: {montant_ttc:.2f}€")
    print(f"Stock restant: {quantite_stock_restante}")
    print(f"Solde client: {compte_client:.2f}€, solde boutique: {compte_boutique:.2f}€")

    # VII & VIII. Alertes stock
    if quantite_stock_restante < 10:
        print("!! Stock bientôt épuisé !!")
    if 10 < quantite_stock_restante < 15 and prix_unitaire > 5:
        print("!! Produit presque en rupture !!")

    # IX. Conversion du total TTC en chaîne
    prix_ttc_chaine = f"{montant_ttc:.2f}€"
    print("Total TTC (chaine):", prix_ttc_chaine)

    # X. Facture simple
    print("\n===== FACTURE =====")
    print(nom_boutique)
    print("Produit:", produit)
    print("Quantité:", qte)
    print(f"Total HT: {montant_ht:.2f}€")
    print(f"TVA: {montant_tva:.2f}€")
    print(f"Total TTC: {montant_ttc:.2f}€")
    print("===================\n")

    # XI. Types de variables
    variables = {
        "nom_boutique": nom_boutique,
        "produit": produit,
        "prix_unitaire": prix_unitaire,
        "quantite_stock": quantite_stock,
        "tva": tva,
        "compte_client": compte_client,
        "compte_boutique": compte_boutique,
        "prix_ht_unitaire": prix_ht_unitaire,
        "prix_ttc_unitaire": prix_ttc_unitaire,
        "qte": qte,
        "montant_ht": montant_ht,
        "montant_tva": montant_tva,
        "montant_ttc": montant_ttc,
        "quantite_stock_restante": quantite_stock_restante,
        "prix_ttc_chaine": prix_ttc_chaine,
    }
    afficher_types(variables)
