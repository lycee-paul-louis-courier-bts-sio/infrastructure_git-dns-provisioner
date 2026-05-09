from dotenv import load_dotenv
import os
import yaml
from github_utils import create_repo_from_template, update_repo_homepage
from infomaniak_utils import add_dns_records
import time

# (Garde tes imports ici)

def afficher_banniere():
    banniere = """
  ╔══════════════════════════════════════════════════════════════════╗
  ║        SCRIPT - CREATION DEPOT GIT / ENREGISTREMENT DNS          ║
  ╚══════════════════════════════════════════════════════════════════╝
    """
    print(banniere)
    print("─" * 55)
    print(" 🛠️  Auteur : Louis MEDO | louis.medo@loutik.fr")
    print(" 🚀  Documentation : https://docs-portfolio.bts-sio.eu")
    print("─" * 55 + "\n")

if __name__ == "__main__":
    afficher_banniere()
    
    print("─" * 55)
    print("[ ÉTAPE 1 ] - Chargement des variables d'environnements")
    print("─" * 55 + "\n")

    # Variables
    load_dotenv()

    GITHUB_API_KEY = os.getenv("GITHUB_API_KEY")
    TEMPLATE_URL = os.getenv("API_URL_TEMPLATE")
    ORG = os.getenv("ORGANIZATION")
    INFOMANIAK_API_KEY = os.getenv("INFOMANIAK_API_KEY")
    DOMAIN = os.getenv("DOMAIN")
    IPV6 = os.getenv("IPV6")
    IPV4 = os.getenv("IPV4")

    variables_obligatoires = ["GITHUB_API_KEY", "API_URL_TEMPLATE", "ORGANIZATION", "INFOMANIAK_API_KEY", "DOMAIN", "IPV6", "IPV4"]

    for var in variables_obligatoires:
        if not os.getenv(var):
            print(f" ❌  Erreur : la variable {var} est manquante ou vide dans le .env !")
        else:
            print(f" ✅  Succès : variable {var} chargée.")

    # Chargement des étudiants depuis le fichier etudiants.yml
    with open("etudiants.yml", "r", encoding="utf-8") as f:
        etudiants = yaml.safe_load(f)
    
    print("─" * 55)
    print(f"[ ÉTAPE 2 ] - Déploiement de {len(etudiants)} portfolios")
    print("─" * 55 + "\n")

    for etudiant in etudiants:

        # ---
        # 1. Construction des variables
        # ---

        if isinstance(etudiant, dict):
            nom = etudiant.get('nom', 'inconnu')
            prenom = etudiant.get('prenom', '')
            slug = f"{nom}-{prenom}".lower().replace(' ', '-')
            nom_complet = f"{prenom} {nom}".title()
        else:
            slug = str(etudiant).lower()
            nom_complet = slug

        repo_name = f"portfolio-{slug}"
        description = f"Portfolio de {nom_complet}, étudiant en BTS SIO au Lycée Paul-Louis Courier."
        homepage = f"https://{slug}.bts-sio.eu"

        print(f"Traitement de {nom_complet} ({repo_name})...")

        # ---
        # 2. Création des enregistrements DNS A et AAAA
        # ---

        success_create, msg_create = add_dns_records(
            INFOMANIAK_API_KEY, DOMAIN, slug, IPV4, IPV6
        )

        if success_create:
            print(f" ✅ Sous domaine créé : {msg_create}")
            
            # ---
            # 3. Création du dépôt
            # ---

            success_create, msg_create = create_repo_from_template(
                GITHUB_API_KEY, TEMPLATE_URL, ORG, repo_name, description
            )

            if success_create:
                print(f" ✅ Dépôt créé : {msg_create}")
                
                # Pause pour l'indexation du dépôt par GitHub
                time.sleep(0.5) 

                # ---
                # 4. Mise à jour de l'URL vers le portfolio de l'étudiant
                # ---

                success_update, msg_update = update_repo_homepage(
                    GITHUB_API_KEY, ORG, repo_name, homepage
                )
                
                if success_update:
                    print(f" ✅ URL configurée : {homepage}")
                else:
                    print(f" ⚠️ Dépôt créé mais échec URL portfolio : {msg_update}")
            else:
                print(f" ❌ Échec création : {msg_create}")
        else:
            print(f" ❌ Échec création : {msg_create}")

print("--- Fin du processus ---")