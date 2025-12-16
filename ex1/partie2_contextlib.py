from contextlib import contextmanager
from pathlib import Path

@contextmanager
def temp_file():
    """
    Gestionnaire de contexte via générateur.
    Tout ce qui est avant 'yield' = __enter__
    Tout ce qui est après 'yield' = __exit__
    """
    path = Path("temp_partie2.txt")
    f = path.open("w")
    try:
        yield f
    finally:
        # Le bloc finally garantit le nettoyage même en cas d'erreur
        f.close()
        if path.exists():
            path.unlink()

# Test du code
if __name__ == "__main__":
    print("--- Test Partie 2 : Contextlib ---")
    with temp_file() as f:
        f.write("Autre test via décorateur\n")
        print("Fichier écrit.")
    
    print("Fichier supprimé automatiquement.")