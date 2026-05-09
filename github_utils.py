import requests
import time

def create_repo_from_template(api_key, template_url, org, name, description):
    # Crée un dépôt depuis un template. Retourne True si succès, False sinon.
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {api_key}",
        "X-GitHub-Api-Version": "2026-03-10"
    }

    payload = {
        "owner": org,
        "name": name,
        "description": description,
        "private": False
    }

    try:
        response = requests.post(template_url, headers=headers, json=payload)

        if response.status_code == 201:
            return True, f"Succès | {name}"
        elif response.status_code == 422:
            return False, f"Échec (422): {response.json().get('message', 'Nom déjà pris ou invalide')} | {name}"
        else:
            return False, f"Échec ({response.status_code}): {response.text} | {name}"
    except Exception as e:
        return False, f"Exception: {e} | {name}"
    
def update_repo_homepage(api_key, org, repo_name, homepage_url):
    # Met à jour l'URL du site web du dépôt
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {api_key}",
        "X-GitHub-Api-Version": "2026-03-10"
    }

    url = f"https://api.github.com/repos/{org}/{repo_name}"
    payload = {"homepage": homepage_url}

    try:
        response = requests.patch(url, headers=headers, json=payload)

        if response.status_code == 200:
            return True, f"URL mise à jour | {homepage_url}"
        else:
            return False, f"Échec PATCH ({response.status_code}): {response.text} | {homepage_url}"
    except Exception as e:
        return False, f"Exception: {e} | {homepage_url}"