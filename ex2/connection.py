from datetime import datetime

class ConnectionManager:
    """
    Gestionnaire de contexte simulant une connexion réseau.
    Gère l'ouverture et la fermeture avec des logs horodatés.
    """
    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        # Simulation de l'établissement de la connexion
        print(f"[{datetime.now()}] >> Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # Ce code s'exécute TOUJOURS, même en cas d'erreur
        print(f"[{datetime.now()}] << Déconnexion de {self.service_name}.")
        
        if exc_type:
            print(f"/!\\ Erreur détectée dans le bloc : {exc_type.__name__} — {exc_value}")
            # Retourner False permet à l'erreur de remonter pour être gérée plus haut
            return False