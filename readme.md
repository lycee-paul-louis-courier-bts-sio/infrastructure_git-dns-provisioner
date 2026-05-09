# Infrastructure - bts-sio_creation-depot-etudiant

![Bannière BTS SIO](https://lycee-paul-louis-courier-bts-sio.github.io/documentation_hebergement-portfolio/assets/banniere_bts-sio.png)

## Contexte

Ce projet est une automatisation SRE permettant le déploiement d'infrastructures pour les étudiants en BTS SIO. Le script résout la problématique de création de masse en automatisant la génération de sous-domaines DNS (enregistrements A et AAAA) sur Infomaniak et la création de dépôts de portfolios GitHub personnalisés à partir d'un template, incluant la configuration de l'URL finale.

-----

## Structure du dépôt

L’organisation du dépôt suit la logique suivante :

```text
.
├── .env.exemple            # Modèle des variables d'environnement nécessaires (ex: GITHUB_API_KEY)
├── .gitignore              # Exclut les fichiers sensibles et temporaires (venv, .env, __pycache__)
├── etudiants.yml           # Fichier listant les données des étudiants cibles (nom, prenom)
├── github_utils.py         # Isolat des fonctions pour l'API GitHub (création depuis le template, MAJ de l'URL)
├── infomaniak_utils.py     # Isolat des fonctions pour l'API Infomaniak (création des enregistrements DNS)
├── main.py                 # Script principal orchestrant le workflow technique
└── requirements.txt        # Dépendances Python du projet (dotenv, requests, pyyaml)
```

* **`github_utils.py`** : Gère la création de dépôt (`create_repo_from_template`) et la mise à jour de la configuration du site web (`update_repo_homepage`).
* **`infomaniak_utils.py`** : Exécute les requêtes POST pour injecter les DNS dans la zone Infomaniak (`add_dns_records`).

---

## Utilisation du projet

### 1. Génération des tokens d'accès

Afin d'authentifier les requêtes API, générez les jetons personnels avec les privilèges adaptés :

**Sur GitHub** :

1. Allez dans les [Paramètres de compte](https://github.com/settings/profile).
2. Naviguez vers les [Developer settings](https://github.com/settings/apps) (en bas à gauche).
3. Créez un [Token classic](https://github.com/settings/tokens) avec uniquement le scope `repo`.

**Sur Infomaniak** :

1. Connectez-vous au [Manager](https://manager.infomaniak.com/v3/1864277/ng/home).
2. Via le menu gauche (icône utilisateurs) : Mon profil > Développeur > Token API.
3. Cliquez sur "Créer un token" avec les scopes : `dns:read`, `dns:write`.

### 2. Cloner le dépôt localement

```bash
git clone https://github.com/lycee-paul-louis-courier-bts-sio/infrastructure_git-dns-provisioner.git
cd infrastructure_git-dns-provisioner
```

*`git clone` télécharge le code source distant sur votre machine locale. `cd` modifie le répertoire courant pour entrer dans le dossier du projet.*

### 3. Préparer l'environnement Python

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

```

*`python -m venv venv` instancie un environnement virtuel isolé. `source venv/bin/activate` (ou `venv\Scripts\activate` sous Windows) l'active pour éviter les conflits de paquets globaux. `pip install -r` lit le fichier et télécharge toutes les librairies requises.*

### 4. Configuration

```bash
cp .env.exemple .env
```

*`cp` crée une copie du fichier d'exemple.* Éditez le fichier `.env` pour y insérer vos tokens et les adresses IP. Ensuite, remplissez le fichier `etudiants.yml` avec la liste des étudiants concernés.

### 5. Lancement de l'orchestrateur

```bash
python main.py
```

*`python main.py` déclenche l'exécution du script, qui lira le fichier YAML et automatisera les actions pour chaque étudiant.*

---

## Ressources

* [Documentation Yaml en Python](https://blog.stephane-robert.info/docs/developper/programmation/python/yaml/)
* [KSuite Infomaniak (Chat interne)](https://ksuite.infomaniak.com/all/euria/1267996/chat/019e06cc-20e1-70bb-921e-7fcd26a7a759)
* [API GitHub : Create repository from template](https://docs.github.com/en/rest/repos/repos?apiVersion=2022-11-28#create-a-repository-using-a-template)
* [API GitHub : Update a repository](https://docs.github.com/en/rest/repos/repos?apiVersion=2022-11-28#update-a-repository)
* [API Infomaniak : Zone records](https://developer.infomaniak.com/docs/api/post/2/zones/%7Bzone%7D/records)

---

## Bonnes pratiques et sécurité

1. **Protection des secrets** : Ne commitez jamais vos tokens. Le fichier `.env` contenant les clés API doit rester strictement local et est ignoré par Git.
2. **Moindre privilège** : Restreignez les droits (scopes) des tokens API au strict minimum requis (`repo` pour GitHub, `dns` pour Infomaniak) pour limiter la surface d'attaque en cas de fuite.
3. **Isolation de l'environnement** : Installez toujours les dépendances dans un `venv` pour assurer la reproductibilité et éviter de corrompre les paquets globaux du système d'exploitation.

---

## 👨‍💻 Mainteneurs

* **Louis MEDO** | [LinkedIn](https://www.linkedin.com/in/louismedo/) | [Portfolio](https://louis.loutik.fr/) | [GitHub](https://github.com/FireToak)

---

<div align="center">
<br>
<small><i>Dernière mise à jour : 9 mai 2026</i></small>
</div>