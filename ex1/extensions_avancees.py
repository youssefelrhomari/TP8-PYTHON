import time

class DatabaseConnection:
    """
    Extension : Gestion d'une connexion fictive avec logs et gestion d'erreurs.
    """
    def __init__(self, db_name):
        self.db_name = db_name

    def __enter__(self):
        print(f"[LOG {time.strftime('%H:%M:%S')}] Tentative de connexion à {self.db_name}...")
        print(f"[LOG] Connexion établie.")
        return self

    def query(self, sql):
        print(f"Executing: {sql}")
        if "ERROR" in sql:
            raise ValueError("Erreur SQL simulée !")

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"[LOG {time.strftime('%H:%M:%S')}] Fermeture de la connexion.")
        
        # Gestion de la reprise sur exception
        if exc_type == ValueError:
            print(f"[ALERTE] Une erreur a été capturée : {exc_val}")
            print("[INFO] Le programme continue malgré l'erreur.")
            return True # Empêche l'erreur de faire planter le programme
        
        return False

# Test des extensions
if __name__ == "__main__":
    print("--- Test Extension : Logs et Erreurs ---")
    
    # Cas avec erreur gérée
    with DatabaseConnection("MaBaseProd") as db:
        db.query("SELECT * FROM users")
        db.query("SELECT * FROM ERROR") # Ceci va déclencher l'exception
    
    print("Le script continue, l'erreur a été absorbée par __exit__.")