# Checklist des corrections — Rapport PFE

Fichier analysé : `rapport/main.tex` (état au 2026-11-08).

**Remarques de lecture**
- Les emplacements sont donnés par section et par numéro de ligne de `main.tex`. Les numéros de page dépendent de la compilation, qui n'a pas été refaite : à compléter après compilation.
- Statuts : ✅ Fait / ⚠️ Partiel / ❌ Non fait.

---

## Priorité 1 — Indispensable

### 1. Labels construits depuis les features utilisées — ✅ Fait
- **Exigence :** expliquer que les étiquettes sont créées à partir des mêmes variables que le modèle utilise.
- **Où :**
  - Chap. Conception, « Schéma de labellisation comportementale » (l. 764) et annexe « Fonction de labellisation comportementale » (`make_label`).
  - Chap. Résultats, « Analyse critique — 100 % accuracy » (l. 1161) : dépendance fonctionnelle entre features et labels.
  - Chap. Résultats, « Validation croisée du modèle » (l. 1176) : phrase sur le lien entre étiquettes et variables.
  - Chap. Résultats, « Limites » : point « Dépendance entre étiquettes et variables ».
  - Chap. Résultats, « Démonstration de l'escalade » (l. 1191) : le modèle reproduit la règle définie dans `make_label`.

### 2. Note 100 % = cohérence interne (Table 4.1) — ✅ Fait
- **Où :** phrase ajoutée juste après `tab:metrics` (l. 1106) : « Ces résultats à 100 % mesurent la cohérence interne… ».
- **Complété par :** « Analyse critique — 100 % accuracy » (l. 1161), qui distingue cohérence interne et généralisation.
- **Tableau mis à jour :** n = 400 (HIGH 149, LOW 178, MEDIUM 73).

### 3. Figure 2.2 renommée en workflow — ✅ Fait
- **Où :** `fig:sequence`, sous-sous-section « Schéma de workflow » (l. 621) et légende « Schéma de workflow — traitement d'une alerte HIGH avec blocage IP » (l. 655).
- **À savoir :** le dessin TikZ garde l'aspect d'un diagramme de séquence (lignes de vie, instants t1 à t7). Seuls le titre et la légende ont changé.
- **Texte associé :** le paragraphe sous la figure (l. 661) distingue maintenant trois durées (1,25 s, 4,5 s, 64 s).

### 4. Nombre d'alertes par couche (Table 3.2) — ✅ Fait
- **Où :** « Stratégie de génération » (l. 943), paragraphe ajouté après la liste des trois couches : environ 1 100 organiques, 200 de niveau élevé, 699 avec IP publiques.
- **Cohérence des chiffres :** 1 100 + 200 + 699 = 1 999 (cohérent avec le total). Le texte précise que les chiffres sont approximatifs et que des alertes se recoupent.
- **À savoir :** c'est un paragraphe, pas une ligne de tableau. Si l'encadrant attend un vrai tableau, il reste à le créer.

### 5. Colonne Authentification (Table 2.5) — ✅ Fait
- **Où :** `tab:endpoints`, « API Flask et réponse automatisée » (l. 845), 4 colonnes.
- **Valeur :** « API Key (prévue) » sur les 6 endpoints.
- **Cohérence :** le paragraphe suivant dit bien que l'authentification n'est pas implémentée dans le prototype.
- **Autre ajustement :** le texte dit maintenant que c'est Shuffle qui déclenche la réponse. `/predict` ne la déclenche plus en interne.

---

## Priorité 2 — Améliorations

### Tableau comparatif des algorithmes IDS — ⚠️ Partiel
- **Où :** « Synthèse des approches ML sur IDS » (l. 466) : trois travaux cités en texte (Gu, Sharafaldin, Catillo).
- **Manque :** il n'y a pas de tableau comparatif des algorithmes. Seuls les tableaux comparatifs SIEM et SOAR existent. Le choix du Random Forest est justifié en texte (« Choix Random Forest », l. 825).

### Métriques par classe pour la validation croisée — ❌ Non fait
- **Où :** « Validation croisée du modèle » (l. 1176) : seules la précision moyenne (99,60 %) et le F1 moyen (99,47 %) sont données, avec leurs écarts-types.
- **Manque :** pas de précision, rappel ou F1 par classe (LOW / MEDIUM / HIGH). Je n'ai pas pu vérifier le contenu de l'image `cross_validation.png`.

### 30 mesures : médiane / min / max / P95 — ✅ Fait
- **Où :** « Performances du pipeline » (l. 1310 et suivantes, nouveau paragraphe l. 1334) et `tab:perf`.
- **Fait :** 30 mesures de classification, moyenne et écart-type (1256 ms ± 56 ms, pipeline complet 4567 ms ± 1271 ms). Médiane (1252 ms), min (1147 ms), max (1366 ms) et P95 (1362 ms) sont maintenant dans le texte de la section « Performances du pipeline ». Les figures `fig:benchmark_classif` et `fig:benchmark_pipeline` sont présentes.

### Légendes des figures 4.5 à 4.12 — ⚠️ Partiel
- **Où :** chap. Résultats, « Tests du pipeline complet » (l. 1203 à 1310). Les légendes existent (l. 1210 à 1304) et sont descriptives.
- **Fait en plus :** la légende du blocage réel est détaillée (l. 1304). Une phrase précise que les deux tests HIGH utilisent des IP différentes (l. 1293).
- **Manque :** je n'ai pas réécrit ces légendes dans cette série de corrections. Je n'ai pas non plus vérifié la numérotation 4.5 à 4.12, qui dépend de la compilation.

### Format IEEE de la bibliographie — ✅ Fait (à vérifier après compilation)
- **Où :** `thebibliography` (l. 1432 et suivantes).
- **Fait :** références [9] à [14] converties (initiales, titre entre « », revue en italique, volume, pages, année). Les 10 documentations et sites web ont le format « Organisation, « Titre », [En ligne]. Disponible sur : URL [Consulté en septembre 2026] ». Les noms de revues des références suivantes sont en italique.
- **À savoir :** pour NIST, j'ai ajouté une URL (`nist.gov/cyberframework`) que tu devrais vérifier.

### Source des « 100 alertes/s » — ❌ Non fait
- **Où :** le chiffre apparaît au Résumé (l. 211), à l'Introduction (l. 286) et dans les besoins fonctionnels (l. 499).
- **Fait :** le Résumé précise « valeur estimée à partir du contexte opérationnel de l'OCP ».
- **Manque :** aucune source ni référence (`\cite`) n'appuie ce chiffre dans l'introduction ou les besoins.

### Conclusion : datasets multi-infrastructures — ✅ Fait
- **Où :** « Analyse critique — 100 % accuracy » (l. 1171) cite explicitement un dataset venant de plusieurs infrastructures, avec des labels d'experts SOC indépendants.
- **Où (conclusion) :** la piste est maintenant dans la Conclusion générale (l. 1427) : constituer un dataset à partir de plusieurs infrastructures différentes, pour vérifier la performance sur des environnements Wazuh variés et mesurer la vraie capacité de généralisation.

---

## Corrections supplémentaires apportées (hors demande de l'encadrant)

- **Blocage réseau réel démontré (agent 001, iptables) :** sous-section « Note sur le Wazuh Active Response » (l. 1295) et figure `fig:blocage_reel` (l. 1304). L'agent 000 refuse l'ordre (erreur 1703), l'agent 001 l'exécute. La limite correspondante est reformulée (« Blocage réseau validé sur un seul agent »).
- **Matrice de corrélation ajoutée :** « Analyse de la corrélation entre les features » (l. 1124), avec `fig:correlation`. Elle explique la corrélation entre `rule_id_enc` et `rule_level` (−0,71).
- **Validation croisée 5-fold ajoutée :** « Validation croisée du modèle » (l. 1176), avec `fig:crossval`. Précision moyenne 99,60 %, F1 moyen 99,47 %.
- **3 temps de réponse distincts mesurés :** `tab:perf` (l. 1310) : classification seule (≈ 1,25 s), pipeline complet (≈ 4,5 s) et bout en bout via Shuffle (≈ 64 s). Cette dernière valeur est cohérente avec la capture Shuffle.
- **Chiffres du dataset corrigés et cohérents :** total de 1 999 alertes ; HIGH 743 (37,2 %), LOW 888 (44,4 %), MEDIUM 368 (18,4 %) ; test n = 400. La note dataset/dashboard donne un écart de 3 343 alertes (5 342 − 1 999). Il ne reste aucune trace des anciens chiffres (3 945, 789, 1 756, 1 397).
- **Sécurité de l'annexe `.env` :** annexe `annexe:env` (l. 1690 et suivantes). Tous les identifiants sont des espaces réservés (`<votre_token_telegram>`, `<mot_de_passe_wazuh>`, etc.), avec une phrase sur la gestion des secrets en production.
- **Prudence scientifique :** phrases ajoutées sur l'escalade (le modèle reproduit la règle définie), sur l'importance des variables (utilité pour le modèle, pas cause réelle) et sur la validation croisée.
- **Mise en page :** `\needspace` ajoutés avant « Analyse de la corrélation… », « Validation croisée… » et les mots-clés du Résumé.

---

## Reste à faire avant la soutenance

1. Compiler le rapport et relever les numéros de page, les figures 2.2 et 4.5 à 4.12, et la présence d'éventuelles pages quasi vides.
2. Décider des points encore ouverts : tableau comparatif des algorithmes IDS (⚠️), métriques par classe en validation croisée (❌), source des 100 alertes/s (❌) et légendes des figures 4.5 à 4.12 (⚠️).
