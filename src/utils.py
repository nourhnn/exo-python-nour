def afficher_types(variables: dict):
    print("\nTypes des variables (fin):")
    for nom, valeur in variables.items():
        print(f"- {nom}: {type(valeur).__name__}")
