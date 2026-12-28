"""Valide api/incidents.py contre la politique C du banc de rejeu."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from api.incidents import correlate, incident_key, reset, should_notify
from scripts.replay_bench import build_features, load_alerts, policy_b, policy_c


def rejouer(df):
    # Retourne (incidents notifiés, notifications, escalades)
    reset()
    notifies = set()
    n_notifs = n_escalades = 0
    for row in df.itertuples(index=False):   # df déjà trié par load_alerts
        key = incident_key(row.src_ip, row.agent_name, row.rule_id)
        incident, event = correlate(key, row.timestamp.to_pydatetime(),
                                    row.pred, int(row.rule_id))
        n_escalades += event == 'escalated'
        if should_notify(incident, event):
            n_notifs += 1
            notifies.add(incident['id'])
    return len(notifies), n_notifs, n_escalades


if __name__ == '__main__':
    df = load_alerts()
    X = build_features(df)
    policy_b(df, X)                # prédiction RF : crée df['pred']
    n_c, _ = policy_c(df)          # référence du banc

    n_incidents, n_notifs, n_escalades = rejouer(df)

    print(f"\n{len(df)} alertes rejouées")
    print(f"Incidents notifiés au moins une fois : {n_incidents} (C dans replay_bench : {n_c})")
    print(f"Notifications (créations + escalades) : {n_notifs}")
    print(f"Escalades                             : {n_escalades}")
    print('OK' if n_incidents == n_c else 'ÉCART')
