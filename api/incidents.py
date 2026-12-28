"""Moteur de regroupement des alertes en incidents (stockage en mémoire)."""
import threading
import uuid
from datetime import timedelta

WINDOW = timedelta(minutes=10)
SEVERITY = {'LOW': 0, 'MEDIUM': 1, 'HIGH': 2}

_incidents = {}            # clé -> incident ouvert
_lock = threading.Lock()


def incident_key(srcip, agent, rule_id):
    # NaN et None ne sont pas des str : ils tombent sur la clé de repli
    if isinstance(srcip, str) and srcip.strip():
        return srcip
    return f"{agent}|{rule_id}"


def _copie(incident):
    # La liste est copiée aussi, pour protéger l'objet interne
    return {**incident, 'rule_ids': list(incident['rule_ids'])}


def correlate(key, ts, label, rule_id):
    # ts : heure de l'alerte Wazuh (datetime aware), pas l'heure actuelle
    with _lock:
        incident = _incidents.get(key)
        if incident is None or ts - incident['last_seen'] > WINDOW:
            incident = {
                'id': str(uuid.uuid4()),
                'key': key,
                'first_seen': ts,
                'last_seen': ts,
                'alert_count': 1,
                'max_label': label,
                'rule_ids': [rule_id],
            }
            _incidents[key] = incident
            event = 'created'
        else:
            # max : une alerte en retard ne fait pas reculer last_seen
            incident['last_seen'] = max(incident['last_seen'], ts)
            incident['alert_count'] += 1
            if rule_id not in incident['rule_ids']:
                incident['rule_ids'].append(rule_id)
            if SEVERITY[label] > SEVERITY[incident['max_label']]:
                incident['max_label'] = label
                event = 'escalated'
            else:
                event = 'updated'
        return _copie(incident), event


def should_notify(incident, event):
    # Notification à la création ou à l'escalade, jamais pour du LOW
    return (event in ('created', 'escalated')
            and SEVERITY[incident['max_label']] >= SEVERITY['MEDIUM'])


def purge_expired(now):
    # Supprime les incidents inactifs depuis plus de WINDOW
    with _lock:
        expires = [k for k, inc in _incidents.items() if inc['last_seen'] < now - WINDOW]
        for k in expires:
            del _incidents[k]


def list_open():
    # Copies des incidents présents dans le store
    with _lock:
        return [_copie(inc) for inc in _incidents.values()]


def reset():
    # Vide le store (tests)
    with _lock:
        _incidents.clear()
