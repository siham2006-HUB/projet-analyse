def corriger_codes_postaux(ventes):
    ventes = ventes.copy()
    ventes["Postal Code"] = ventes["Postal Code"].astype(str).str.zfill(5)
    return ventes


def supprimer_doublons(ventes):
    return ventes.drop_duplicates(
        subset=ventes.columns.drop("Row ID")
    ).copy()