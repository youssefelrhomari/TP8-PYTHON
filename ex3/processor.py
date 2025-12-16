import csv
from datetime import datetime
from contextlib import ExitStack

class BatchProcessor:
    """
    Gestionnaire de contexte pour traiter un fichier CSV et logger les opérations.
    Gère l'ouverture et la fermeture sécurisée de deux fichiers simultanés.
    """
    def __init__(self, csv_path, log_path):
        self.csv_path = csv_path
        self.log_path = log_path
        self.stack = None # Pour stocker le gestionnaire de pile
        self.reader = None
        self.log_file = None

    def __enter__(self):
        # On initialise la pile de contextes
        self.stack = ExitStack()
        
        try:
            # 1. Ouverture du fichier de log (en mode ajout 'a')
            self.log_file = self.stack.enter_context(open(self.log_path, 'a', encoding='utf-8', newline=''))
            self._ecrire_log(f"--- Démarrage session pour {self.csv_path} ---")

            # 2. Ouverture du fichier CSV (en mode lecture 'r')
            csv_file = self.stack.enter_context(open(self.csv_path, 'r', encoding='utf-8', newline=''))
            self.reader = csv.reader(csv_file)
            
            return self

        except Exception as e:
            self.stack.close()
            # On relance l'erreur pour avertir le programme principal
            raise e

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Gestion de la fin du bloc
        if exc_type:
            self._ecrire_log(f"ERREUR CRITIQUE INTERROMPANT LE TRAITEMENT : {exc_val}")
        else:
            self._ecrire_log("Fin de session : Traitement terminé avec succès.")
        
        # Fermeture automatique de TOUS les fichiers ouverts via le stack
        self.stack.close()
        
        # Retourner False propage l'exception s'il y en a une
        return False

    def _ecrire_log(self, message):
        """Méthode utilitaire interne pour formater les logs."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_file.write(f"[{timestamp}] {message}\n")
        # On force l'écriture sur le disque immédiatement
        self.log_file.flush() 

    def traiter_donnees(self):
        """Lit le CSV ligne par ligne et simule un traitement."""
        row_count = 0
        for row in self.reader:
            if not row: continue # Sauter les lignes vides
            
            # Simulation d'un traitement
            # Ici, on suppose que le CSV contient : [Opération, Valeur]
            operation = row[0] if len(row) > 0 else "Inconnu"
            
            print(f"Traitement en cours : {operation}...")
            
            # Simulation d'une erreur si une ligne contient "CRASH"
            if operation == "CRASH":
                raise ValueError("Donnée corrompue détectée dans le CSV !")
                
            row_count += 1
            
        self._ecrire_log(f"Succès : {row_count} opérations traitées.")