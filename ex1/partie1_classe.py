from pathlib import Path

class TempFileWriter:
    """
    Gestionnaire de contexte manuel.
    Crée un fichier à l'entrée et le supprime à la sortie.
    """
    def __enter__(self):
        self.filepath = Path("temp_partie1.txt")
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Fermeture propre du fichier
        self.f.close()
        # Suppression du fichier (nettoyage)
        if self.filepath.exists():
            self.filepath.unlink()
        
        # Retourner False permet de propager les exceptions s'il y en a
        return False

# Test du code
if __name__ == "__main__":
    print("--- Test Partie 1 : Classe Manuelle ---")
    with TempFileWriter() as f:
        f.write("Contenu temporaire via Classe\n")
        print("Fichier écrit et existant pendant ce bloc.")
    
    print("Fichier supprimé automatiquement après le bloc.")