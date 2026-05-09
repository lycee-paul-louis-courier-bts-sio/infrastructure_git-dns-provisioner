import requests

import requests

def add_dns_records(api_key: str, domain: str, subdomain: str, ipv4: str, ipv6: str) -> tuple:
    url = f"https://api.infomaniak.com/2/zones/{domain}/records"
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json',
    }

    records = [
        {"source": subdomain, "target": ipv4, "ttl": "300", "type": "A"},
        {"source": subdomain, "target": ipv6, "ttl": "300", "type": "AAAA"}
    ]

    for payload in records:
        try:
            response = requests.post(url=url, headers=headers, json=payload)
            if response.status_code != 201:
                return False, f"Échec ({response.status_code}) sur {payload['type']} | {subdomain}.{domain}"
        except Exception as e:
            return False, f"Exception: {e} | {subdomain}.{domain}"

    return True, f"Succès A et AAAA | {subdomain}.{domain}"