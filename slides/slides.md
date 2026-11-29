---
theme: default
title: AI-Enhanced SOAR for Automated Incident Response in Enterprise SIEM
titleTemplate: '%s'
info: |
  Soutenance PFE — Master D3SI — FSA Béni Mellal — 2025-2026
author: Hamza Saidi
colorSchema: light
aspectRatio: 16/9
canvasWidth: 1280
fonts:
  sans: Inter
  mono: Fira Code
transition: fade
mdc: true
exportFilename: soutenance-pfe-hamza-saidi
layout: cover
---

<div class="cover-badge">Projet de fin d'études</div>

# AI-Enhanced SOAR for Automated Incident Response in Enterprise SIEM

<div class="sub">Une couche de classification par apprentissage automatique entre Wazuh et Shuffle</div>

<div class="cover-meta">
<div><div class="lab">Présenté par</div><div class="val"><b>Hamza Saidi</b><br>Master Data Science et Sécurité des Systèmes d'Information</div></div>
<div><div class="lab">Encadrant pédagogique</div><div class="val">Pr. Mohamed El Fezazi<br>FSA Béni Mellal</div></div>
<div><div class="lab">Encadrants professionnels</div><div class="val">M. Fahmi Abderrahim<br>M. Erraji Hamza</div></div>
<div><div class="lab">Année universitaire</div><div class="val">2025 – 2026</div></div>
</div>

<!--
[0:00 – 0:27] Bonjour. Je m'appelle Hamza Saidi, Master Data Science et Sécurité des Systèmes d'Information. Mon projet de fin d'études s'est déroulé à l'OCP. Le titre est en anglais : ajouter une couche d'intelligence artificielle entre un SIEM et un SOAR. Merci aux encadrants et au jury.
-->

---

<div class="kicker">Sommaire</div>

# Au programme

<div class="cards c3" style="margin-top:4px">
<div class="card" style="border-top:8px solid var(--red)"><div class="big" style="font-size:40px">1</div><h3 style="margin-top:6px">Contexte et problème</h3><p class="small">Organisme, saturation du SOAR, objectifs</p></div>
<div class="card" style="border-top:8px solid var(--blue)"><div class="big" style="font-size:40px">2</div><h3 style="margin-top:6px">État de l'art</h3><p class="small">SIEM, SOAR, ML et l'échec de CICIDS2017</p></div>
<div class="card" style="border-top:8px solid var(--violet)"><div class="big" style="font-size:40px">3</div><h3 style="margin-top:6px">Conception</h3><p class="small">Architecture en cinq couches</p></div>
</div>
<div class="cards c3" style="margin-top:18px">
<div class="card" style="border-top:8px solid var(--orange)"><div class="big" style="font-size:40px">4</div><h3 style="margin-top:6px">Réalisation</h3><p class="small">Dataset, features, modèle, API, workflow</p></div>
<div class="card" style="border-top:8px solid var(--green)"><div class="big" style="font-size:40px">5</div><h3 style="margin-top:6px">Résultats</h3><p class="small">Escalade comportementale et tests</p></div>
<div class="card" style="border-top:8px solid var(--navy)"><div class="big" style="font-size:40px">6</div><h3 style="margin-top:6px">Bilan</h3><p class="small">Contributions, limites, perspectives</p></div>
</div>

<!--
[0:27 – 0:41] Le plan : contexte et problème, état de l'art, conception, réalisation, résultats, et le bilan avec les limites.
-->

---
class: sparse
---

<div class="kicker">Contexte</div>

# L'organisme d'accueil

<div class="row" style="gap:26px; align-items:stretch">
<div class="col card blue" style="padding:22px 26px">
<div style="display:flex; justify-content:space-between; align-items:baseline; gap:10px"><h3 style="font-size:30px">Groupe OCP</h3><span class="small">depuis 1920</span></div>
<ul style="margin-top:12px">
<li><b>Premier exportateur mondial</b> de phosphate</li>
<li>Présent dans plus de <b>160 pays</b></li>
<li>Khouribga, Benguerir, Youssoufia, Jorf Lasfar, Safi</li>
</ul>
</div>
<div class="col card accent" style="padding:22px 26px">
<h3 style="font-size:30px">Mon stage</h3>
<div class="frow" style="margin-top:12px"><span>Site</span><b>Benguerir</b></div>
<div class="frow"><span>Unité</span><b>Laverie de Gantour</b></div>
<div class="frow"><span>Département</span><b>Maintenance</b></div>
<div class="frow"><span>Durée</span><b>4 mois · mars à juillet 2026</b></div>
<div class="frow"><span>Domaine</span><b>Cybersécurité industrielle</b></div>
</div>
</div>
<!--
[0:41 – 1:06] L'OCP, premier exportateur mondial de phosphate. Mon stage : quatre mois à Benguerir, laverie de Gantour, département Maintenance. Le point clé : de plus en plus de machines industrielles sont connectées au réseau. Donc plus de risques, donc besoin de surveillance.
-->
---
class: sparse
---

<div class="kicker">Contexte et problème</div>

# Un SOAR sans triage sature comme le SIEM


<div style="display:grid; grid-template-columns: 300px 1fr; gap:28px; margin-top:6px; align-items:center">
<div class="card dark" style="text-align:center; padding:26px 18px"><div class="big" style="font-size:66px">≈100</div><div class="cap" style="font-size:23px">événements par seconde<br><span style="font-size:19px">collectés par le SIEM (EPS)</span></div></div>
<div>
<div style="font-size:18px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--red); margin-bottom:8px">Sans triage</div>
<div style="display:flex; align-items:center; gap:12px; margin-bottom:26px; font-size:22px; line-height:1.3">
<div class="card blue" style="padding:12px 20px"><b>SIEM</b></div>
<div class="small" style="min-width:120px; text-align:center"><b style="color:var(--red)">toutes les alertes</b></div>
<div class="card violet" style="padding:12px 20px"><b>SOAR</b></div>
<div class="card warn" style="padding:12px 20px"><b>Analystes saturés</b></div>
</div>
<div style="font-size:18px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--green); margin-bottom:8px">Avec notre couche de triage</div>
<div style="display:flex; align-items:center; gap:12px; font-size:22px; line-height:1.3">
<div class="card blue" style="padding:12px 20px"><b>SIEM</b></div>
<div class="card accent" style="padding:12px 20px; background:var(--green-soft)"><b>Classification ML</b></div>
<div class="card violet" style="padding:12px 20px"><b>SOAR</b></div>
<div class="card accent" style="padding:12px 20px"><b>Seul l'utile arrive</b></div>
</div>
</div>
</div>

<div class="banner" style="margin-top:36px; text-align:center">Idée proposée par l'auteur, <b>validée par l'encadrant OCP</b> &nbsp;·&nbsp; 6 besoins, 4 contraintes, dont <b>réponse &lt; 2&nbsp;s</b></div>

<!--
[1:06 – 1:44] Le SIEM de l'OCP traite environ cent événements par seconde. Ce qui en sort dépasse largement ce que des analystes peuvent traiter à la main. Sans triage, le SOAR reçoit tout, et les analystes restent saturés dans un autre outil. Avec ma couche de classification, seul l'utile arrive. C'est mon idée, validée par mon encadrant OCP. Le système devait répondre en moins de deux secondes.
-->

---
class: sparse1
---

<div class="kicker">État de l'art</div>

# Les trois choix : SIEM, SOAR, modèle

<div class="row" style="gap:22px; align-items:stretch">
<div class="col card blue" style="padding:22px 24px">
<div style="display:flex; justify-content:space-between; align-items:baseline; gap:10px"><h3 style="font-size:30px">Wazuh 4.9.2</h3><span class="small">SIEM</span></div>
<ul style="margin-top:12px">
<li>Open source</li>
<li>Règles MITRE ATT&amp;CK</li>
<li>Webhook natif</li>
</ul>
</div>
<div class="col card violet" style="padding:22px 24px">
<div style="display:flex; justify-content:space-between; align-items:baseline; gap:10px"><h3 style="font-size:30px">Shuffle 2.2.0</h3><span class="small">SOAR</span></div>
<ul style="margin-top:12px">
<li>Open source et léger</li>
<li>Blocs HTTP natifs</li>
<li>Conditions sur les flèches</li>
</ul>
</div>
<div class="col card orange" style="padding:22px 24px">
<div style="display:flex; justify-content:space-between; align-items:baseline; gap:10px"><h3 style="font-size:30px">Random Forest</h3><span class="small">ML</span></div>
<ul style="margin-top:12px">
<li>Gu 2019 : <b>F1 98,7&nbsp;%</b> sur DoS</li>
<li>Catillo 2022 : <b>domain shift</b></li>
<li>Interprétable et portable</li>
</ul>
</div>
</div>

<p class="small" style="margin-top:14px">Écartés pour leur coût de licence : Splunk, QRadar, Cortex XSOAR</p>

<div class="banner green" style="margin-top:14px; font-size:25px"><b>Mon approche :</b> apprendre sur les alertes Wazuh elles-mêmes, et y ajouter le comportement</div>

<!--
[1:44 – 2:19] Trois choix. Wazuh comme SIEM : open source, règles MITRE, webhook natif. Shuffle comme SOAR : léger, blocs HTTP natifs. Random Forest comme modèle : Gu obtient 98,7 % sur les jeux publics. Mais Catillo montre qu'il se généralise mal quand on change de domaine. D'où mon approche : apprendre sur les alertes Wazuh elles-mêmes, et y ajouter le comportement.
-->

---

<div class="kicker">État de l'art</div>

# Pourquoi CICIDS2017 a échoué

<div class="row" style="gap:30px; align-items:center">
<div class="col" style="flex:1.05; text-align:center">
<img src="/images/confusion_matrix_random_forest.png" style="width:100%; border:1px solid var(--line); border-radius:8px; background:#fff" />
<div class="small" style="margin-top:6px">Random Forest sur CICIDS2017</div>
</div>
<div class="col" style="flex:1">
<div class="card warn" style="margin-bottom:16px"><div class="big" style="color:var(--red)">60,9&nbsp;%</div><div class="cap">du pouvoir discriminant : features réseau <b>absentes des alertes Wazuh</b></div></div>
<div class="card warn" style="margin-bottom:16px"><div class="big" style="color:var(--red)">2&nbsp;436</div><div class="cap">LOW prédits BENIGN</div></div>
<div class="banner" style="font-size:24px">D'où un <b>dataset natif Wazuh</b></div>
</div>
</div>

<!--
[2:19 – 2:51] Ma première approche utilisait CICIDS2017. Elle a échoué. 60,9 % du pouvoir de décision vient de cinq variables réseau : des tailles et des débits de paquets. Ces informations n'existent pas dans une alerte Wazuh. Résultat : 2 436 attaques faibles classées comme trafic normal. D'où ma décision : construire mon propre dataset.
-->

---

<div class="kicker">Conception</div>

# Architecture en cinq couches

<div class="arch" style="margin-top:6px">
<div class="layer sim"><div class="n">Couche 1</div><div class="t">Simulation</div><div class="tech">simulate_attacks.py</div><div class="d">4 types d'attaques</div></div>
<div class="link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>
<div class="layer siem"><div class="n">Couche 2</div><div class="t">SIEM</div><div class="tech">Wazuh 4.9.2</div><div class="d">Détecte et envoie en webhook</div></div>
<div class="link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>
<div class="layer soar"><div class="n">Couche 3</div><div class="t">SOAR</div><div class="tech">Shuffle 2.2.0</div><div class="d">Orchestre le flux</div></div>
<div class="link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>
<div class="layer ia"><div class="n">Couche 4</div><div class="t">IA</div><div class="tech">Flask + Random Forest</div><div class="d">Label et score</div></div>
<div class="link"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg></div>
<div class="layer rep"><div class="n">Couche 5</div><div class="t">Réponse</div><div class="tech">Actions auto</div><div class="d">Blocage, Telegram, e-mail, journal</div></div>
</div>

<div class="row" style="gap:20px; margin-top:26px; align-items:stretch">
<div class="col" style="flex:1.25"><div class="code-box" style="font-size:22px; padding:18px 22px; height:100%; box-sizing:border-box; white-space:normal"><span class="c">// réponse de POST /predict</span><br>{ <span class="s">"label"</span>: <span class="s">"HIGH"</span>,<br>&nbsp;&nbsp;<span class="s">"confidence"</span>: 0.88,<br>&nbsp;&nbsp;<span class="s">"action"</span>: <span class="s">"BLOCK_AND_ALERT"</span> }</div></div>
<div class="col" style="flex:1"><div class="banner" style="font-size:26px; height:100%; box-sizing:border-box; display:flex; align-items:center"><span>Couches reliées en <b>JSON</b> : chacune est remplaçable</span></div></div>
</div>

<!--
[2:51 – 3:18] Cinq couches. Simulation : je génère les attaques. Wazuh détecte et envoie. Shuffle orchestre. Mon API Flask classe et renvoie un label avec une probabilité. Puis la réponse : blocage, Telegram, e-mail ou journal. Les couches n'échangent que du JSON, donc chacune est remplaçable.
-->

---
class: sparse
---

<div class="kicker">Réalisation</div>

# Le dataset : 1&nbsp;999 alertes natives

<div class="row" style="gap:34px">
<div class="col" style="flex:1">
<div class="card accent" style="margin-bottom:14px"><h3>1. Organiques</h3><p class="small">≈ 1&nbsp;100 · simulate_attacks.py</p></div>
<div class="card blue" style="margin-bottom:14px"><h3>2. Injectées</h3><p class="small">≈ 200 · niveaux 10 et 12</p></div>
<div class="card orange"><h3>3. IP malveillantes</h3><p class="small">≈ 699 · score AbuseIPDB</p></div>
</div>
<div class="col" style="flex:1.15; padding-top:6px">
<div class="bar-row"><div class="lab" style="width:120px">LOW</div><div class="track"><div class="fill" style="width:44.4%; background:var(--green)"></div></div><div class="val" style="width:210px; white-space:nowrap">888 · 44,4&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:120px">HIGH</div><div class="track"><div class="fill" style="width:37.2%; background:var(--red)"></div></div><div class="val" style="width:210px; white-space:nowrap">743 · 37,2&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:120px">MEDIUM</div><div class="track"><div class="fill" style="width:18.4%; background:var(--orange)"></div></div><div class="val" style="width:210px; white-space:nowrap">368 · 18,4&nbsp;%</div></div>
<p class="small" style="margin-top:20px">Découpage 80 / 20 stratifié : 400 alertes de test</p>
</div>
</div>

<!--
[3:18 – 3:50] 1 999 alertes, en trois couches. Environ 1 100 organiques : de vraies attaques détectées par Wazuh. 200 injectées pour les niveaux 10 et 12. Et 699 avec de vraies IP malveillantes, pour la réputation. Répartition : LOW 44 %, HIGH 37 %, MEDIUM 18 %. Et 400 alertes gardées pour le test.
-->

---
class: sparse
---

<div class="kicker">Réalisation</div>

# Les 11 features

<div class="row" style="gap:20px; align-items:stretch">
<div class="col card" style="border-top:7px solid var(--blue)">
<h3>Natives Wazuh <span class="small">(6)</span></h3>
<div class="frow" style="margin-top:8px"><code>rule_id_enc</code></div><div class="frow"><code>rule_level</code><b>26,85&nbsp;%</b></div><div class="frow"><code>groups_count</code></div><div class="frow"><code>has_mitre</code></div><div class="frow"><code>src_ip_private</code><span>1,13&nbsp;%</span></div><div class="frow"><code>fired_times</code><span>5,17&nbsp;%</span></div>
</div>
<div class="col card" style="border-top:7px solid var(--orange); background:#fffaf2">
<h3>Comportementales <span class="small">(4)</span></h3>
<div class="frow" style="margin-top:8px"><code>alert_frequency_5min</code><b>13,10&nbsp;%</b></div><div class="frow"><code>repeat_rule_10min</code><b>13,84&nbsp;%</b></div><div class="frow"><code>hour_of_day</code></div><div class="frow"><code>is_business_hours</code><span>1,78&nbsp;%</span></div>
</div>
<div class="col card" style="border-top:7px solid var(--red)">
<h3>Threat intelligence <span class="small">(1)</span></h3>
<div class="frow" style="margin-top:8px"><code>ip_abuse_score</code><b>8,32&nbsp;%</b></div>
<p class="small" style="margin-top:14px">AbuseIPDB, 0 si IP privée</p>
</div>
</div>

<!--
[3:50 – 4:18] Onze variables, trois familles. Six natives, lues directement dans l'alerte. Quatre comportementales, et c'est ma contribution : la fréquence sur cinq minutes, les répétitions sur dix minutes, l'heure, les heures ouvrables. Je les calcule en temps réel. Et une de threat intelligence : le score AbuseIPDB.
-->

---
class: sparse
---

<div class="kicker">Réalisation</div>

# Construction des labels et escalade comportementale

<div class="row" style="gap:28px">
<div class="col" style="flex:1.6">
<table><tbody>
<tr><th style="width:170px">Niveau Wazuh</th><th>Label</th><th>Escalade si…</th></tr>
<tr><td><b>7 et plus</b></td><td><span class="chip r">HIGH</span></td><td class="small" style="font-size:21px">toujours</td></tr>
<tr><td><b>5 – 6</b></td><td><span class="chip o">MEDIUM</span></td><td style="font-size:21px">fréq ≥ 10, rép ≥ 8 ou abuse ≥ 80 : <span class="chip r">HIGH</span></td></tr>
<tr><td><b>3 – 4</b></td><td><span class="chip g">LOW</span></td><td style="font-size:21px">fréq ≥ 15, rép ≥ 10 ou abuse ≥ 80 : <span class="chip o">MEDIUM</span></td></tr>
</tbody></table>
</div>
<div class="col" style="flex:1">
<div class="card accent" style="margin-bottom:14px"><h3>Même niveau, labels différents</h3></div>
<div class="card warn"><h3>Une limite que j'assume</h3><p class="small">ces règles utilisent les mêmes variables que le modèle</p></div>
</div>
</div>

<!--
[4:18 – 4:59] Il me fallait des étiquettes, personne ne me les avait données. Niveau 7 et plus : HIGH. Niveau 5 à 6 : MEDIUM. Niveau 3 à 4 : LOW. Et trois critères font monter d'un cran : la fréquence, la répétition, ou un score AbuseIPDB supérieur à 80. Donc même niveau, étiquettes différentes. Et j'assume une limite : ces règles utilisent les mêmes variables que le modèle. J'y reviens dans deux slides.
-->

---

<div class="kicker">Réalisation</div>

# Workflow Shuffle et actions

<div style="display:flex; align-items:center; gap:10px; margin:6px 0 28px 0">
<div class="card violet" style="padding:12px 18px; font-size:22px"><b>Webhook</b></div>
<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#10233f" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
<div class="card violet" style="padding:12px 18px; font-size:22px"><b>POST /predict</b></div>
<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#10233f" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
<div class="card violet" style="padding:12px 18px; font-size:22px"><b>Extraction du label</b></div>
<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#10233f" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
<div class="card" style="padding:12px 18px; font-size:22px"><b>3 branches</b></div>
</div>

<div class="cards c3">
<div class="card" style="border-top:8px solid var(--red)"><span class="chip r">HIGH</span><p style="margin-top:14px"><b>Blocage de l'IP</b></p><p class="small" style="margin-top:6px">Telegram et e-mail, avec le contexte</p></div>
<div class="card" style="border-top:8px solid var(--orange)"><span class="chip o">MEDIUM</span><p style="margin-top:14px"><b>Notification</b></p><p class="small" style="margin-top:6px">message court, à l'analyste</p></div>
<div class="card" style="border-top:8px solid var(--green)"><span class="chip g">LOW</span><p style="margin-top:14px"><b>Journal</b></p><p class="small" style="margin-top:6px">incidents.json</p></div>
</div>

<!--
[4:59 – 5:33] Le workflow côté SOAR. Un webhook reçoit l'alerte, mon API est appelée, puis trois branches partent. HIGH : blocage de l'IP par Active Response, plus Telegram et e-mail. MEDIUM : notification courte. LOW : simple journal. Le changement pour l'équipe : l'analyste ne reçoit plus une alerte à traiter, il reçoit une alerte avec l'action déjà prise.
-->

---

<div class="kicker">Résultats</div>

# Résultats du modèle V2

<div class="row" style="gap:30px">
<div class="col" style="flex:.8">
<div class="card dark" style="margin-bottom:16px"><div class="big" style="font-size:64px">100&nbsp;%</div><div class="cap">accuracy sur 400 alertes<br><b>cohérence avec les labels, pas une généralisation</b></div></div>
<table><tbody>
<tr><th>Classe</th><th>F1</th><th>Support</th></tr>
<tr><td>HIGH</td><td>1,00</td><td>149</td></tr>
<tr><td>LOW</td><td>1,00</td><td>178</td></tr>
<tr><td>MEDIUM</td><td>1,00</td><td>73</td></tr>
</tbody></table>
</div>
<div class="col" style="flex:1.2">
<div style="font-size:18px; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); margin-bottom:10px">Importance des features</div>
<div class="bar-row"><div class="lab" style="width:230px">rule_level</div><div class="track"><div class="fill" style="width:26.85%"></div></div><div class="val">26,85&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:230px">repeat_rule_10min</div><div class="track"><div class="fill" style="width:13.84%; background:var(--orange)"></div></div><div class="val">13,84&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:230px">alert_frequency_5min</div><div class="track"><div class="fill" style="width:13.1%; background:var(--orange)"></div></div><div class="val">13,10&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:230px">ip_abuse_score</div><div class="track"><div class="fill" style="width:8.32%; background:var(--red)"></div></div><div class="val">8,32&nbsp;%</div></div>
<div class="bar-row"><div class="lab" style="width:230px">fired_times</div><div class="track"><div class="fill" style="width:5.17%"></div></div><div class="val">5,17&nbsp;%</div></div>
</div>
</div>
<div class="banner" style="margin-top:20px; font-size:25px"><code style="background:#26446f;color:#fff">rule_level</code> : <b>39,74&nbsp;% (V1) à 26,85&nbsp;% (V2)</b></div>

<!--
[5:33 – 6:09] 100 % d'accuracy sur les 400 alertes de test, F1 de 1,00. J'y reviens juste après. Le vrai résultat : le niveau de la règle passe de 39,7 à 26,9 %. Les deux variables comportementales montent à 13,8 et 13,1 %, la réputation d'IP à 8,3. Donc 35 % de la décision vient de ce qu'un simple seuil ne voit pas.
-->

---

<div class="kicker">Résultats</div>

# Validation du modèle

<div class="row" style="gap:24px; align-items:stretch">
<div class="col card blue" style="padding:22px 26px">
<h3 style="font-size:28px">Validation croisée, 5 plis</h3>
<div class="frow" style="margin-top:12px"><span>Accuracy moyenne</span><b>99,60 % ± 0,26</b></div>
<div class="frow"><span>F1-macro moyen</span><b>99,47 % ± 0,34</b></div>
<div class="frow"><span>Plis</span><b>99,25 % à 100 %</b></div>
<p class="small" style="margin-top:14px">Le résultat ne dépend pas du découpage : le modèle est stable</p>
</div>
<div class="col card orange" style="padding:22px 26px">
<h3 style="font-size:28px">Corrélation des features</h3>
<div class="frow" style="margin-top:12px"><code>rule_id_enc ↔ rule_level</code><b>−0,71</b></div>
<div class="frow"><code>freq ↔ repeat</code><b>+0,72</b></div>
<p class="small" style="margin-top:14px">Chaque règle Wazuh a un niveau fixe : les deux variables portent la même information</p>
</div>
</div>

<div class="banner" style="margin-top:24px; font-size:25px"><b>Lecture honnête :</b> stabilité confirmée, mais les étiquettes viennent des mêmes variables que le modèle — c'est de la <b>cohérence interne</b>, pas de la généralisation</div>

<!--
[6:09 – 6:54] Un score de 100 %, ça se vérifie. La validation croisée : je découpe en cinq et je teste cinq fois. 99,6 % de moyenne, écart-type 0,26 : le résultat ne dépend pas de mon découpage. La corrélation : identifiant de règle et niveau sont liés à moins 0,71, chaque règle Wazuh ayant un niveau fixe. Et ma conclusion honnête : mes étiquettes viennent des mêmes variables que le modèle. C'est de la cohérence interne, pas de la généralisation.
-->

---

<div class="kicker">Résultat clé</div>

# Escalade comportementale

<p style="margin-bottom:10px; font-size:23px; color:var(--muted)">Même alerte, <code>rule.level = 5</code>, répétée 9 fois depuis la même source</p>

<div class="esc">
<div class="rl"></div>
<div class="cell hd">1</div><div class="cell hd">2</div><div class="cell hd">3</div><div class="cell hd">4</div><div class="cell hd">5</div><div class="cell hd">6</div><div class="cell hd">7</div><div class="cell hd">8</div><div class="cell hd">9</div>
</div>
<div class="esc">
<div class="rl">Répétitions sur 10 min<br><span style="font-weight:400;color:var(--muted)">repeat_rule_10min</span></div>
<div class="cell k">0</div><div class="cell k">1</div><div class="cell k">2</div><div class="cell k">3</div><div class="cell k">4</div><div class="cell k">5</div><div class="cell k">6</div><div class="cell k">7</div><div class="cell k" style="color:var(--red);font-weight:800">8</div>
</div>
<div class="esc">
<div class="rl">Seuil Shuffle<br><span style="font-weight:400;color:var(--muted)">rule.level ≥ 7</span></div>
<div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div><div class="cell n">MEDIUM</div>
</div>
<div class="esc">
<div class="rl">Notre Random Forest</div>
<div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell m">MEDIUM</div><div class="cell h">HIGH</div>
</div>



<div class="banner green" style="margin-top:26px; font-size:26px"><b>9<sup>e</sup> alerte : HIGH à 58 %.</b> Une règle fixe sur le niveau aurait répondu MEDIUM les neuf fois.</div>

<!--
[6:54 – 7:44] Si vous ne retenez qu'une slide, c'est celle-ci. Une même alerte, niveau 5, répétée neuf fois depuis la même source. En haut, un seuil classique : il répond MEDIUM les neuf fois, parce qu'il regarde chaque alerte toute seule. En bas, mon modèle : il garde MEDIUM pendant huit répétitions, la probabilité monte de 49 à 53 %. Puis à la neuvième il bascule en HIGH à 58 %, et le blocage part tout seul. C'est ça, l'apport : la criticité dépend du comportement, pas seulement du niveau.
-->

---

<div class="kicker">Validation</div>

# Tests de bout en bout

<div class="cards c3" style="margin-top:4px">
<div class="card" style="border-top:8px solid var(--green)"><span class="chip g">LOW</span><div class="big" style="margin-top:14px; font-size:48px; color:var(--navy)">98&nbsp;%</div><p class="cap">Règle 5715</p><p style="margin-top:6px">Journal</p></div>
<div class="card" style="border-top:8px solid var(--orange)"><span class="chip o">MEDIUM</span><div class="big" style="margin-top:14px; font-size:48px; color:var(--navy)">63&nbsp;%</div><p class="cap">Règle 31103 (XSS)</p><p style="margin-top:6px">Notification</p></div>
<div class="card" style="border-top:8px solid var(--red)"><span class="chip r">HIGH</span><div class="big" style="margin-top:14px; font-size:48px; color:var(--navy)">94&nbsp;%</div><p class="cap">Règle 5712 (SSH)</p><p style="margin-top:6px">Blocage déclenché + alertes</p></div>
</div>
<div class="row" style="gap:20px; margin-top:22px; align-items:stretch">
<div class="col" style="flex:1.5">
<table><tbody>
<tr><th>Temps mesuré</th><th>Moyenne</th><th>Écart-type</th></tr>
<tr><td><b>Classification seule</b></td><td><b>1&nbsp;256 ms</b></td><td>56 ms</td></tr>
<tr><td>Pipeline complet avec réponse</td><td>4&nbsp;567 ms</td><td>1&nbsp;271 ms</td></tr>
<tr><td>Bout en bout via Shuffle</td><td>≈ 64 s</td><td>Orborus</td></tr>
</tbody></table>
</div>
<div class="col card dark" style="flex:.75"><div class="big" style="font-size:46px">30</div><div class="cap">mesures · p95 à 1&nbsp;362 ms<br>objectif BNF1 &lt; 2&nbsp;s respecté</div></div>
</div>

<!--
[7:44 – 8:23] Trois scénarios réels. LOW à 98 %, SSH réussie, journalisée. MEDIUM à 63 %, injection XSS, notifiée. HIGH à 94 %, brute force SSH, bloqué. Les temps mesurés : la classification seule, 1 256 millisecondes sur trente mesures. L'exigence de deux secondes est respectée. Le pipeline complet monte à 4,5 secondes. Et le bout en bout via Shuffle atteint 64 secondes, à cause d'Orborus, pas du modèle.
-->

---
class: sparse
---

<div class="kicker">Validation</div>

# Le blocage est réel

<div class="row" style="gap:26px; align-items:center">
<div class="col" style="flex:1.7">
<img src="/images/blocage_pipeline_complet.png" style="width:100%; border-radius:8px; border:1px solid var(--line)" />
</div>
<div class="col" style="flex:1">
<div class="card warn" style="margin-bottom:16px"><h3>Agent 000 : refus</h3><p class="small">erreur 1703 — le manager ne peut pas se bloquer lui-même, c'est normal</p></div>
<div class="card accent"><h3>Agent 001 : exécuté</h3><p class="small">règle <code>DROP</code> ajoutée dans iptables, le trafic de l'IP est coupé</p></div>
</div>
</div>

<!--
[8:23 – 8:56] Je voulais prouver que le blocage est réel, pas seulement déclenché. Premier essai sur l'agent 000, le manager Wazuh : refus, erreur 1703. Normal, le serveur ne se bloque pas lui-même. J'ai donc installé un agent sur une vraie machine, l'agent 001. La règle DROP apparaît dans iptables : tout le trafic de l'attaquant est coupé.
-->

---
class: sparse
---

<div class="kicker">Discussion</div>

# Limites et perspectives

<div class="row" style="gap:26px">
<div class="col card warn" style="padding:22px 26px">
<h3 style="font-size:28px">Limites</h3>
<ul style="margin-top:12px">
<li>Étiquettes issues des mêmes variables</li>
<li>Dataset de laboratoire (1&nbsp;999)</li>
<li>Blocage validé sur un seul agent</li>
</ul>
</div>
<div class="col card accent" style="padding:22px 26px">
<h3 style="font-size:28px">Perspectives</h3>
<ul style="margin-top:12px">
<li>Données de production OCP</li>
<li>Agents sur tout le parc</li>
<li>Tests de charge, puis LSTM</li>
</ul>
</div>
</div>

<!--
[8:56 – 9:26] Quatre limites. Mes étiquettes viennent des mêmes variables que le modèle. Un dataset de laboratoire de 1 999 alertes. Et un blocage validé sur un seul agent. Les perspectives : les données de production de l'OCP, les agents sur tout le parc, des tests de charge, et un LSTM.
-->

---
class: sparse
---

<div class="kicker">Conclusion</div>

# Ce qu'il faut retenir

<div class="cards c3" style="margin-top:4px">
<div class="card" style="border-top:8px solid var(--red)"><h3>Problème</h3><p>100 EPS, un SOAR qui allait saturer</p></div>
<div class="card" style="border-top:8px solid var(--blue)"><h3>Solution</h3><p>Random Forest entre Wazuh et Shuffle</p></div>
<div class="card" style="border-top:8px solid var(--green)"><h3>Résultat</h3><p>Classification en 1,256&nbsp;s, blocage réel validé</p></div>
</div>
<p class="small" style="margin-top:20px; font-size:21px"><b>Mes contributions</b><br><span class="chip">Problème identifié</span><span class="chip">Diagnostic CICIDS</span><span class="chip">Features comportementales</span><span class="chip">Labellisation</span><span class="chip">API et blocage</span><span class="chip">Infrastructure</span></p>

<div class="banner green" style="margin-top:18px; font-size:27px"><b>Apport central :</b> même niveau Wazuh, criticités différentes selon le comportement</div>

<!--
[9:26 – 10:03] Le problème : cent événements par seconde en entrée du SIEM, et un SOAR qui allait saturer. La solution : un Random Forest entre Wazuh et Shuffle. Le résultat : une classification en 1,256 seconde et un blocage réel validé. Et la phrase à retenir : deux alertes de même niveau Wazuh peuvent avoir des criticités différentes selon leur comportement. Merci de votre attention.
-->

---
layout: end
---

# Merci de votre attention

<p>Place à vos questions</p>
