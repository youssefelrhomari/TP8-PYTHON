from contextlib import ExitStack
from datetime import datetime
from connection import ConnectionManager

# --- Extension 1 : LoggerMixin ---
class LoggerMixin:
    """Ajoute une capacité de log automatique."""
    def log(self, message):
        print(f"[LOG AUTO {datetime.now().strftime('%H:%M:%S')}] {message}")

class AdvancedConnection(ConnectionManager, LoggerMixin):
    """Combine la connexion et le logger via héritage multiple."""
    def envoyer_donnees(self, data):
        self.log(f"Envoi de '{data}' vers {self.service_name}")

# --- Extension 2 : Multiples connexions ---
print("--- EXTENSION : Multiples connexions avec ExitStack ---")

services = ["AWS_Zone_A", "Azure_Zone_B", "GCP_Zone_C"]

try:
    with ExitStack() as stack:
        # On ouvre dynamiquement N connexions
        connexions = [
            stack.enter_context(AdvancedConnection(nom)) 
            for nom in services
        ]
        
        print(f"\n[MÉTIER] {len(connexions)} services sont connectés simultanément.")
        
        # Utilisation des connexions
        for conn in connexions:
            conn.envoyer_donnees("Ping test")

        # Simulation d'une erreur pendant le traitement par lot
        print("\n[MÉTIER] Une erreur survient pendant le traitement...")
        raise ValueError("Timeout réseau simulé")

except ValueError as e:
    print(f"\n[CATCH] Erreur capturée : {e}")
    print("Regardez au-dessus : TOUTES les connexions ont été fermées proprement.")