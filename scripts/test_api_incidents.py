"""Teste la corrélation en incidents via /predict (test_client, sans serveur)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.app import app
from api.incidents import reset


def alerte(minute):
    # Brute force SSH depuis la même IP publique
    return {
        'timestamp': f'2026-06-07T09:{minute:02d}:00.000+0000',
        'rule': {'id': '5712', 'level': 10, 'description': 'SSH brute force',
                 'firedtimes': 8, 'groups': ['syslog', 'sshd', 'authentication_failures'],
                 'mitre': {'tactic': ['Credential Access']}},
        'agent': {'id': '001', 'name': 'ocp'},
        'data': {'srcip': '185.220.101.1'},
    }


def test_incidents():
    reset()
    client = app.test_client()

    reponses = []
    for minute in (0, 1, 2, 17):       # la 4e arrive 15 min après la 3e
        resp = client.post('/predict', json=alerte(minute))
        assert resp.status_code == 200, resp.status_code
        reponses.append(resp.get_json())

    notifs = [r['notify'] for r in reponses]
    ids = [r['incident']['id'] for r in reponses]
    print(f"notify : {notifs}")
    print(f"events : {[r['incident_event'] for r in reponses]}")

    assert notifs == [True, False, False, True], notifs
    assert len(set(ids[:3])) == 1, 'les 3 premières doivent former un seul incident'
    assert ids[3] != ids[0], 'la 4e doit ouvrir un nouvel incident'
    assert reponses[2]['incident']['alert_count'] == 3

    # L'ancien incident a été purgé : seul le nouveau reste ouvert
    ouverts = client.get('/incidents').get_json()
    assert [i['id'] for i in ouverts] == [ids[3]], ouverts


if __name__ == '__main__':
    test_incidents()
    print('OK')
