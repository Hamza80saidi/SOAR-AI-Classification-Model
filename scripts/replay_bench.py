"""Banc de rejeu : compare 3 politiques de notification sur les alertes enregistrées."""
import glob, sys, os
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model.predict import model, le_label, FEATURE_NAMES, _encode_rule_id, _is_private

WINDOW = pd.Timedelta(minutes=10)
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        'data', 'simulated')


def load_alerts():
    # Lit les CSV de data/simulated, les concatène, convertit 'timestamp', trie
    files = sorted(glob.glob(os.path.join(DATA_DIR, '*.csv')))
    df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    df['timestamp'] = pd.to_datetime(df['timestamp'], utc=True)
    df = df.sort_values('timestamp').reset_index(drop=True)
    return df


def build_features(df):
    # Mêmes transformations que model/train.py
    df['rule_id_enc'] = df['rule_id'].map(_encode_rule_id)
    df['groups_count'] = df['rule_groups'].fillna('').map(lambda x: len(x.split(',')) if x else 0)
    df['has_mitre'] = df['mitre_tactic'].notna().astype(int)
    df['src_ip_private'] = df['src_ip'].map(_is_private)
    df['fired_times'] = df['fired_times'].fillna(1).clip(upper=100)
    return df[FEATURE_NAMES]


def policy_a(df):
    # Règle classique : 1 notification par alerte de rule_level >= 7
    # Retourne (notifications, nombre d'IP sources couvertes)
    notif = df['rule_level'] >= 7
    return int(notif.sum()), int(df.loc[notif, 'src_ip'].nunique())


def policy_b(df, X):
    # Modèle RF : 1 notification par alerte prédite HIGH ou MEDIUM
    df['pred'] = le_label.inverse_transform(model.predict(X))
    notif = df['pred'].isin(['HIGH', 'MEDIUM'])
    return int(notif.sum()), int(df.loc[notif, 'src_ip'].nunique())


def group_incidents(df, notify_mask):
    # Alertes d'une même clé espacées de moins de WINDOW = 1 incident ;
    # 1 notification par incident contenant au moins 1 alerte où notify_mask est True.
    # Retourne (notifications, nombre d'IP sources couvertes).
    d = df.sort_values('timestamp').copy()
    d['notify'] = notify_mask
    # groupby ignore les NaN : sans clé de repli, les alertes sans src_ip disparaîtraient.
    # On les regroupe par agent + règle (ex. dpkg, netstat).
    d['key'] = d['src_ip'].fillna(d['agent_name'].astype(str) + '|' + d['rule_id'].astype(str))
    gap = d.groupby('key')['timestamp'].diff()         # écart avec l'alerte précédente (même clé)
    new = gap.isna() | (gap > WINDOW)                  # 1re alerte de la clé, ou écart > 10 min
    d['incident'] = new.groupby(d['key']).cumsum()     # numéro d'incident par clé
    # Un incident = une ligne ; on garde son IP source (NaN pour les clés de repli)
    inc = d.groupby(['key', 'incident']).agg(notify=('notify', 'any'), src_ip=('src_ip', 'first'))
    notifies = inc[inc['notify']]
    return int(len(notifies)), int(notifies['src_ip'].nunique())


def policy_a_prime(df):
    # A' : règle rule_level >= 7 + le même regroupement en incidents que C
    return group_incidents(df, df['rule_level'] >= 7)


def policy_c(df):
    # V2 : RF (HIGH/MEDIUM) + regroupement en incidents
    return group_incidents(df, df['pred'].isin(['HIGH', 'MEDIUM']))


if __name__ == '__main__':
    df = load_alerts()
    X = build_features(df)

    n_a, ip_a = policy_a(df)
    n_a2, ip_a2 = policy_a_prime(df)
    n_b, ip_b = policy_b(df, X)   # doit passer avant C : crée df['pred']
    n_c, ip_c = policy_c(df)

    print(f"\n{len(df)} alertes rejouées, {df['src_ip'].nunique()} IP sources distinctes "
          f"({df['src_ip'].isna().sum()} alertes sans IP)\n")
    print(f"{'politique':<36}{'notifications':>14}{'réduction vs A (%)':>20}"
          f"{'réduction vs B (%)':>20}{'IP couvertes':>14}")
    for nom, n, ips in [('A  - rule_level >= 7', n_a, ip_a),
                        ("A' - rule_level >= 7 + incidents", n_a2, ip_a2),
                        ('B  - Random Forest', n_b, ip_b),
                        ('C  - RF + regroupement incidents', n_c, ip_c)]:
        print(f"{nom:<36}{n:>14}{100 * (1 - n / n_a):>19.1f}%"
              f"{100 * (1 - n / n_b):>19.1f}%{ips:>14}")

    print(f"\nIP notifiées en plus par B vs A : {ip_b - ip_a} "
          "(à valider avec des labels indépendants).")
    if ip_c != ip_b:
        print(f"⚠ C notifie {ip_c} IP contre {ip_b} pour B : le regroupement perd des IP.")
