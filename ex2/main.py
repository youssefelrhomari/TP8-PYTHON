from contextlib import ExitStack
from datetime import datetime
from connection import ConnectionManager

print("--- PARTIE 2 : Cas Normal (Logs + Connexion) ---")

with ExitStack() as stack:
    # 1. Ouverture du fichier de log via le stack
    log_file = stack.enter_context(open("log_exercice2.txt", "a", encoding="utf-8"))
    
    # 2. Ouverture de la connexion via le stack
    conn = stack.enter_context(ConnectionManager("Serveur API_V1"))
    
    # Action métier
    timestamp = datetime.now()
    message = f"[{timestamp}] Tâche effectuée avec succès sur {conn.service_name}\n"
    
    # Écriture dans le fichier log
    log_file.write(message)
    print("Action : Données écrites dans log_exercice2.txt")

print("\n--- PARTIE 3 : Simulation d'Erreur ---")

try:
    with ExitStack() as stack:
        print("Initialisation des ressources...")
        log_file = stack.enter_context(open("log_exercice2.txt", "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager("Base_Prod_Y"))
        
        print("Tentative de traitement critique...")
        # Simulation d'un crash
        raise RuntimeError("Arrêt d'urgence du système !")
        
        # Cette ligne ne sera jamais atteinte
        log_file.write("Ceci ne sera pas écrit.\n")

except RuntimeError as e:
    print(f"\n[PROGRAMME PRINCIPAL] Exception attrapée hors du bloc : {e}")

print("\n[VERIFICATION] Vérifiez votre console : La déconnexion a dû se faire AVANT le message 'Exception attrapée'.")