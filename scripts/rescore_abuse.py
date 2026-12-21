"""
rescore_abuse.py
----------------
Recalcule la colonne ip_abuse_score d'un CSV d'alertes exporté, avec les vrais
scores AbuseIPDB. Les autres colonnes sont réécrites telles quelles.

Le CSV n'est pas modifié si le score d'au moins une IP publique n'a pas pu être
obtenu (clé absente, erreur réseau, quota dépassé).

Usage :
    python scripts/rescore_abuse.py data/simulated/wazuh_alerts_XXXX.csv
"""

import sys
import pandas as pd

from export_wazuh_alerts import get_abuse_score, abuse_failures


def rescore(csv_path):
    # dtype=str + keep_default_na=False : aucune autre valeur n'est reformatée
    df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)

    df['ip_abuse_score'] = df['src_ip'].apply(get_abuse_score)

    if abuse_failures:
        print(f"❌ Score indisponible pour {len(abuse_failures)} IP : CSV non modifié.")
        sys.exit(1)

    df.to_csv(csv_path, index=False)

    print("\nScore par IP source :")
    for ip, group in df.groupby('src_ip'):
        scores = ', '.join(str(s) for s in sorted(group['ip_abuse_score'].unique()))
        print(f"  {ip or '(vide)':20s} score={scores:>3s}  ({len(group)} alertes)")
    print(f"\n✅ {csv_path} mis à jour")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage : python scripts/rescore_abuse.py <fichier.csv>")
        sys.exit(2)
    rescore(sys.argv[1])
