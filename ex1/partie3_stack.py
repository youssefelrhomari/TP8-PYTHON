from contextlib import ExitStack

# Liste des fichiers à créer
paths = ["a.txt", "b.txt", "c.txt"]

print("--- Test Partie 3 : ExitStack ---")

with ExitStack() as stack:
    # On ouvre tous les fichiers un par un et on les ajoute au stack
    # stack.enter_context() s'assure que __enter__ et __exit__ sont appelés pour chacun
    files = [stack.enter_context(open(p, "w")) for p in paths]
    
    for i, f in enumerate(files):
        f.write(f"Contenu du fichier {paths[i]}\n")
        print(f"Écriture dans {paths[i]}")

print("Tous les fichiers sont fermés correctement.")