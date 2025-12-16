import csv
from processor import BatchProcessor

# --- 1. Préparation des données (Génération du CSV) ---
csv_filename = "operations.csv"
log_filename = "journal.log"

print("Création du fichier CSV de test...")
with open(csv_filename, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["Mise_a_jour_Client", "ID_450"])
    writer.writerow(["Calcul_Facture", "REF_2023"])
    writer.writerow(["Envoi_Email", "user@test.com"])
    
    writer.writerow(["CRASH", "Erreur voulue"]) 
    writer.writerow(["Archivage", "Dossier_X"])

# --- 2. Exécution du BatchProcessor ---
print("\n--- DÉBUT DU TRAITEMENT ---")

try:
    with BatchProcessor(csv_filename, log_filename) as batch:
        batch.traiter_donnees()
        print("Traitement terminé dans le bloc Python.")

except Exception as e:
    print(f"\n[Main] Une exception a été attrapée : {e}")

# --- 3. Vérification du résultat ---
print("\n--- CONTENU DU FICHIER LOG (Vérification) ---")
try:
    with open(log_filename, 'r', encoding='utf-8') as f:
        print(f.read())
except FileNotFoundError:
    print("Le fichier log n'existe pas (Erreur anormale).")