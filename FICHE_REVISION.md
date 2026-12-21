# FICHE DE RÉVISION — Soutenance PFE
## AI-Enhanced SOAR — Hamza Saidi

*Basée sur `rapport/main.tex` (état du 2026-11-08).*

---

## INTRODUCTION

- **Le problème :** le SIEM de l'OCP génère environ 100 alertes par seconde (valeur estimée). Un SOAR placé derrière sans tri reçoit le même flux brut et sature comme le SIEM.
- **Ma proposition :** insérer une couche ML de triage (Random Forest) entre Wazuh et Shuffle, qui classe chaque alerte en LOW / MEDIUM / HIGH.
- **Le périmètre :** prototype de laboratoire (VM, alertes simulées), pas un déploiement en production.

---

## CHAPITRE 1 — Contexte, État de l'art

**1.1 OCP**
- Leader mondial des phosphates. Stage à **Benguerir**, **laverie de Gantour**, département **Maintenance**.
- Programme **OCP 4.0** : transformation numérique. Convergence IT/OT, donc de nouveaux risques (systèmes industriels autrefois isolés, maintenant exposés).

**1.2 Cybersécurité industrielle**
- Équipements hétérogènes, forte exigence de disponibilité, convergence IT/OT.
- Attaques MITRE ATT&CK reproduites dans le projet : **T1110** (force brute), **T1046** (scan de ports), **T1190** (exploitation web), **T1078** (comptes valides).

**1.3 SIEM**
- Un SIEM agrège les événements, les corrèle avec des règles et génère des alertes (niveau de 1 à 15 dans Wazuh).
- Comparé à Splunk, IBM QRadar et Elastic. **Wazuh** retenu : open source, gratuit, règles MITRE, webhook natif, image Docker officielle.

**1.4 SOAR**
- Un SOAR orchestre la réponse (workflows, appels d'outils, actions). Il réduit le MTTR.
- Comparé à TheHive, Cortex XSOAR et Swimlane. **Shuffle 2.2.0** retenu : open source, léger, webhook et blocs HTTP natifs. Son manque de conditionnel natif est contourné par des conditions sur les flèches.

**1.5 ML sur IDS**
- Random Forest : bons résultats sur les datasets de référence (Gu et al. : meilleur que SVM et Naive Bayes sur CICIDS2017).
- **Échec de CICIDS2017** : ses features les plus importantes sont des mesures de trafic réseau (`Bwd Packet Length Min` 18,8 %, `Dst Port` 12,5 %, `Fwd Packet Length Max` 10,5 %…). Les 5 premières pèsent **60,9 %** du pouvoir discriminant et **aucune n'existe dans une alerte Wazuh**. Résultat : le modèle classait les alertes LOW comme BENIGN.
- Autres travaux cités : Sharafaldin (manque de généralisation entre domaines), Catillo (domain shift), Hindy (taxonomie).

**1.6 Positionnement**
- Approche **domain-native** : entraîner le modèle sur les alertes du système cible, avec des features comportementales (fréquence, répétition) et de réputation d'IP.

---

## CHAPITRE 2 — Analyse des besoins et Conception

**2.1 Problématique et objectifs**
- Insérer une couche ML de triage qui tient compte de la fréquence, de la répétition et de la réputation IP.
- Deux alertes de même niveau peuvent avoir des criticités différentes selon le contexte.

**2.2 Les 7 besoins fonctionnels**
- **BF1** surveiller les logs et générer des alertes.
- **BF2** transmettre chaque alerte au SOAR via webhook.
- **BF3** classer en LOW / MEDIUM / HIGH avec une probabilité.
- **BF4** escalader selon le comportement temporel.
- **BF5** bloquer l'IP via Wazuh Active Response (HIGH).
- **BF6** notifier par Telegram et email avec le contexte.
- **BF7** exposer `/health` et `/stats`.

**2.3 Les 4 besoins non fonctionnels**
- **BNF1** temps de réponse API < 2 s.
- **BNF2** ressources limitées : 10 Go RAM, 4 vCPU.
- **BNF3** tout en Docker (composants serveur).
- **BNF4** reproductibilité : dataset généré depuis Wazuh.

**2.4 Architecture en 5 couches**
1. **Simulation** : `simulate_attacks.py` écrit des logs d'attaque.
2. **SIEM** : Wazuh 4.9.2 détecte et envoie un webhook.
3. **SOAR** : Shuffle 2.2.0 orchestre le flux.
4. **IA** : API Flask + Random Forest classifient l'alerte.
5. **Réponse** : blocage IP, Telegram, email, journalisation.

- **Les 11 features (3 catégories)**
  - *Natives Wazuh (6)* : `rule_id_enc`, `rule_level`, `groups_count`, `has_mitre`, `src_ip_private`, `fired_times`.
  - *Temporelles (4)* : `alert_frequency_5min`, `repeat_rule_10min`, `hour_of_day`, `is_business_hours`.
  - *Threat intelligence (1)* : `ip_abuse_score` (AbuseIPDB).
- **`make_label` et l'escalade**
  - Les étiquettes sont créées par la fonction `make_label`, qui combine niveau, fréquence, répétition et score d'abus.
  - HIGH si : level ≥ 7 **ou** freq ≥ 10 **ou** repeat ≥ 8 **ou** abuse ≥ 80.
  - LOW : level 3–4 et freq < 15 et repeat < 10 et abuse < 80.
  - MEDIUM : level 5–6 et freq < 10 et repeat < 8 et abuse < 80.
  - Exemple : une alerte level 5 (MEDIUM) passe en HIGH à la 8e répétition.
- **Le pipeline Flask + Shuffle**
  - Shuffle appelle `POST /predict` seulement pour obtenir le niveau de criticité (LOW / MEDIUM / HIGH + probabilité).
  - Les endpoints `/respond/high`, `/respond/medium`, `/respond/low` existent et peuvent être appelés directement (blocage, notifications). Au total 6 endpoints, avec `/health` et `/stats`.
  - Authentification : *prévue* (API Key), non implémentée dans le prototype.
- **Le workflow Shuffle**
  - Webhook → Http 1 (`POST /predict`) → Shuffle Tools (extraction du label) → branches conditionnelles : Email 1 (HIGH), Email 2 (MEDIUM), Shuffle Tools 2 (LOW, journalisation).
  - Statut *Running* visible sur la capture : le workflow est actif.
- **Pourquoi Random Forest** : gère le déséquilibre (`class_weight='balanced'`), interprétable (`feature_importances_`), portable sur CPU (XGBoost GPU/CUDA posait problème).

---

## CHAPITRE 3 — Implémentation

**3.1 Environnement**
- VirtualBox, Ubuntu Server 24.04 LTS, 10 Go RAM, 4 vCPU, disque 100 Go (LVM).
- Réseau Host-Only 192.168.56.100 + NAT, accès par tunnel SSH.
- Python 3.12.3, scikit-learn 1.4.2.
- **7 conteneurs Docker** : Wazuh Manager, Indexer, Dashboard (v4.9.2) + Shuffle Frontend, Backend, OpenSearch, Orborus. (Le conteneur `tenzir` vu sur la capture est un worker temporaire créé par Orborus.)

**3.2 Dataset : 1 999 alertes, 3 couches**
- **~1 100** alertes organiques (`simulate_attacks.py`, détectées par Wazuh).
- **~200** alertes de niveau élevé (level 10 et 12) injectées dans `alerts.json`.
- **~699** alertes avec IP publiques malveillantes (pour activer `ip_abuse_score`).
- 1 100 + 200 + 699 = 1 999 (approximatif : certaines alertes se recoupent).
- **Distribution : HIGH 743 (37,2 %), LOW 888 (44,4 %), MEDIUM 368 (18,4 %).**
- Séparation 80 / 20 stratifiée → **400 alertes de test**.
- Attention : les 5 342 alertes du dashboard Wazuh incluent les alertes système (démarrages, SCA, rootcheck), exclues du dataset. Écart de 3 343.

**3.3 Historique temporel thread-safe**
- Historique en mémoire (deque, thread-safe) pour calculer fréquence 5 min et répétition 10 min.
- Ordre critique : calculer les features **avant** de mettre l'historique à jour (sinon l'alerte se compte elle-même).

**3.4 Preprocessing (en bref)**
- Encodage de `rule_id`, comptage des groupes, booléens MITRE et IP privée, `firedtimes` plafonné à 100, `ip_abuse_score` = 0 pour les IP privées (appel AbuseIPDB avec cache et timeout 2 s pour les publiques).

**3.5 Les 6 difficultés majeures**

| Problème | Solution |
|---|---|
| Modèle CICIDS → tout classé BENIGN | Dataset natif Wazuh + features sémantiques |
| XGBoost GPU/CPU incompatible | Random Forest sur CPU |
| Orborus timeout workers | `SWARM=off` + `BASE_URL=192.168.56.100` |
| `/home` plein à 100 % (×2) | Extension LVM via VBoxManage (×2) |
| `ossec.conf` écrasé au restart | Modifier `wazuh_manager.conf` (bind mount) |
| Docker daemon timeout (too many open files) | `sysctl` inotify + restart containerd |

**3.6 Ma contribution personnelle**
- Identification du problème (SOAR sans triage = saturation), idée validée par M. Erraji Hamza.
- Diagnostic de l'incompatibilité CICIDS/Wazuh, changement d'approche.
- Feature engineering comportemental + historique thread-safe.
- Labellisation dynamique (`make_label`).
- Intégration AbuseIPDB (cache, fallback).
- API Flask V2 (6 endpoints).
- Wazuh Active Response (blocage IP via l'API JWT Wazuh).
- Résolution des difficultés d'infrastructure (Docker, LVM, Orborus, ossec.conf).
- Tests et validation : 3 scénarios, escalade, test avec une vraie IP publique.

---

## CHAPITRE 4 — Résultats

**4.1 Performances : 100 % sur 400 tests**
- Précision, rappel et F1 = 1,00 pour les 3 classes (supports : HIGH 149, LOW 178, MEDIUM 73).
- **Pourquoi 100 % ?** Les étiquettes sont construites à partir des mêmes variables que celles du modèle. C'est de la **cohérence interne**, pas de la généralisation.

**4.1.2 Importance des features (V2)**
- `rule_level` **26,85 %** (contre 39,74 % en V1) ; `repeat_rule_10min` 13,84 % ; `alert_frequency_5min` 13,10 % ; `ip_abuse_score` 8,32 % ; `fired_times` 5,17 % ; `is_business_hours` 1,78 % ; `src_ip_private` 1,13 %.
- L'importance indique ce que le modèle utilise, pas la cause réelle de la criticité.

**4.1.3 Corrélation**
- `rule_id_enc` ↔ `rule_level` = **−0,71** : dans Wazuh, chaque `rule.id` a un niveau fixe, donc les deux variables donnent en partie la même information.
- `alert_frequency_5min` ↔ `repeat_rule_10min` = +0,72 (logique : brute force = fréquence élevée + répétition).

**4.1.5 Analyse critique du 100 % (fuite de données)**
- `rule_level` est directement utilisé dans `make_label` : le modèle apprend une règle qu'il connaît déjà. C'est une **fuite d'information** entre étiquettes et variables (corrélation feature-label).
- Même sans `rule_level`, le modèle reste à 100 % car `rule_id_enc` le remplace.
- À distinguer : **cohérence interne** (réelle et utile) et **généralisation** (non démontrée).

**4.1.6 Validation croisée 5 plis**
- Précision moyenne **99,60 % ± 0,26 %** ; F1 moyen **99,47 % ± 0,34 %** ; plis entre 99,25 % et 100 %.
- Confirme la stabilité, mais ne supprime pas le lien étiquettes/variables.

**4.2 Escalade comportementale (le résultat clé)**
- Même `rule.level = 5` : alertes 1 à 8 → MEDIUM (49–53 %), à la 9e (`repeat_rule_10min` = 8) → **HIGH** (58 %).
- Impossible avec un seuillage Shuffle sur `rule.level` (Shuffle n'a pas de mémoire entre exécutions).
- Nuance : le modèle applique la règle d'escalade que **j'ai définie** dans `make_label`, il ne la découvre pas seul.

**4.3 Les 3 scénarios**
- **LOW** : alerte journalisée dans `incidents.json` (exécution Shuffle FINISHED, source webhook).
- **MEDIUM** : XSS (rule 31103, level 6) → email compact.
- **HIGH** : brute force SSH (rule 5712) → blocage + Telegram enrichi + email avec « Blocage IP : Exécuté ». Test avec IP publique malveillante (AbuseIPDB score = 100).
- **Blocage réel** : l'agent 000 (le serveur Wazuh) refuse (erreur 1703) ; l'**agent 001** exécute `firewall-drop` → règle **DROP dans iptables**.
- Les deux tests HIGH sont distincts : notification (185.220.101.1) et blocage réel (198.51.100.25).

**4.3.4 Les 3 temps de réponse**
- Classification seule : **1256 ms** (± 56 ms, 30 mesures). Médiane 1252, min 1147, max 1366, P95 1362.
- Pipeline complet (avec notifications et blocage) : **4567 ms** (± 1271 ms).
- Bout en bout via Shuffle : **≈ 64 s** (lenteur du composant Orborus dans la VM).
- BNF1 (< 2 s) respecté pour la classification.

**4.4 Discussion : ML vs seuillage Shuffle**
- Le ML apporte : une probabilité graduée, l'escalade selon le comportement et la réputation IP, et une interface découplée (on réentraîne le modèle, Shuffle ne change pas).
- Un espace de décision à 11 dimensions contre 1 seule (`rule.level`).

**4.4.2 Les 6 limites**
1. Dataset de labo (1 999 alertes, IP simulées).
2. `ip_abuse_score` inactif sur les IP privées.
3. `is_business_hours` : timestamps peu diversifiés (1,78 %).
4. Dépendance entre étiquettes et variables (raison des scores très élevés).
5. Blocage validé sur un seul agent (001).
6. Serveur Flask de développement : mono-thread, sans authentification ni HTTPS (Gunicorn + Nginx requis).

**4.5 Les 5 perspectives**
1. Dataset de production OCP.
2. Déploiement d'agents Wazuh pour le blocage effectif.
3. Containerisation de l'API (Docker + Gunicorn).
4. Détection multi-étapes (LSTM).
5. Tests de charge (plusieurs dizaines d'alertes par seconde).

---

## CONCLUSION

- **3 contributions :** (1) pipeline complet Wazuh → Shuffle → IA → réponse ; (2) modèle à 11 variables dont des variables de comportement et de réputation IP ; (3) réponse automatique réelle, jusqu'au blocage de l'IP dans le pare-feu.
- **Limite assumée :** étiquettes construites avec les mêmes variables que le modèle → scores très élevés, généralisation non prouvée.
- **Perspectives :** dataset de production étiqueté par des experts ; dataset multi-infrastructures ; agents Wazuh sur plusieurs machines ; LSTM.

---

## CHIFFRES CLÉS À RETENIR

**Dataset**
- **1 999** alertes ; test **400** (80/20 stratifié) ; **11** features ; **3** classes.
- HIGH **743** (37,2 %) · LOW **888** (44,4 %) · MEDIUM **368** (18,4 %).
- Couches : ~1 100 + ~200 + ~699. Dashboard Wazuh : 5 342 alertes (écart 3 343).

**Modèle**
- Random Forest, 200 arbres, `class_weight='balanced'`.
- Importance (rapport) : `rule_level` 26,85 % · `repeat_rule_10min` 13,84 % · `alert_frequency_5min` 13,10 % · `ip_abuse_score` 8,32 % · `fired_times` 5,17 %.
- `rule_id_enc` et `groups_count` sont aussi parmi les plus importants, mais le rapport ne donne pas leurs valeurs.
- Corrélation `rule_id_enc` ↔ `rule_level` : −0,71.
- Validation croisée : **99,60 % ± 0,26 %** (F1 99,47 % ± 0,34 %).
- Escalade : level 5, **8 répétitions** → HIGH.

**Temps**
- **1256 ms** (classification) · **4567 ms** (pipeline complet) · **≈ 64 s** (bout en bout).

**IP et erreurs**
- **185.220.101.1** : test de notification (IP publique malveillante, AbuseIPDB score 100).
- **198.51.100.25** : test du blocage réel dans iptables.
- IP simulées du labo : plages privées (10.x, 192.168.x), `ip_abuse_score` = 0.
- Serveur API / VM : 192.168.56.100.
- **Erreur Wazuh 1703** : « Action not available for Manager » (ordre de blocage envoyé à l'agent 000).
- Agent qui bloque réellement : **001**.

**CICIDS2017**
- 5 premières features = **60,9 %** du pouvoir discriminant, aucune présente dans Wazuh.

---

## QUESTIONS PIÈGES + RÉPONSES

**1. « Pourquoi 100 % ? C'est suspect, non ? »**
Oui, et je l'ai écrit moi-même dans le rapport. Les étiquettes sont construites avec `make_label` à partir des mêmes variables que celles du modèle. Il apprend donc une règle qu'il connaît déjà. Ce 100 % mesure la **cohérence interne**, pas la généralisation. La validation croisée (99,60 %) confirme la stabilité, mais ne supprime pas ce lien.

**2. « Le blocage marche vraiment ? »**
Oui, sur l'**agent 001** : la commande `firewall-drop` a ajouté une règle DROP dans iptables (capture dans le rapport). Sur l'agent 000 (le serveur Wazuh), Wazuh refuse avec l'erreur 1703, c'est normal : le serveur ne se bloque pas lui-même. Pour protéger toute l'infrastructure, il faudrait un agent par machine.

**3. « Pourquoi avoir abandonné CICIDS2017 ? »**
Ses features sont des mesures de trafic réseau (longueur de paquets, ports…). Les 5 premières font 60,9 % du pouvoir discriminant et **aucune n'existe dans une alerte Wazuh**. Le modèle classait les alertes LOW comme BENIGN. D'où l'approche domain-native : entraîner sur les alertes du système cible.

**4. « Quelle est ta vraie contribution ? »**
Voir le point 3.6 : l'idée de la couche de triage, le diagnostic CICIDS/Wazuh, les features comportementales, le schéma de labellisation `make_label`, l'API Flask, le blocage Active Response, et la résolution des problèmes d'infrastructure.

**5. « Pourquoi ne pas faire simplement `rule.level >= 7` dans Shuffle ? »**
Parce que Shuffle n'a pas de mémoire entre deux exécutions. Une alerte level 5 restera MEDIUM pour toujours avec un seuil. Mon modèle la fait passer en HIGH après 8 répétitions, ou si l'IP a un score AbuseIPDB de 100. *(Nuance honnête : c'est la règle que j'ai définie dans `make_label` que le modèle reproduit.)*

**6. « Ça marcherait en production ? »**
Pas tel quel. C'est un prototype de labo : dataset simulé (1 999 alertes), API en serveur de développement (mono-thread, sans authentification ni HTTPS), blocage validé sur un seul agent. Il faudrait des données OCP réelles étiquetées par des experts, Gunicorn + Nginx + HTTPS + authentification, des agents Wazuh sur les machines et des tests de charge.

**7. « Pourquoi 64 secondes de bout en bout ? C'est trop lent. »**
Le modèle ne prend que 1,25 s. Les 64 s viennent du composant Orborus de Shuffle, lent à distribuer les tâches dans une VM aux ressources limitées. En production avec plus de puissance, ce temps serait beaucoup plus court.
