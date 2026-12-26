# AI Trading Desk — simulateur uniquement

Projet de départ Python pour analyser plusieurs marchés et simuler du day trading.
**Aucun ordre réel n'est envoyé.** Le portefeuille est fictif (10 000 €).

## Installation
1. Installer Python 3.11 ou plus récent.
2. Décompresser le dossier.
3. Dans un terminal, ouvrir le dossier puis exécuter :

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Ce qui est inclus
- Tableau de bord Streamlit.
- Six agents logiciels spécialisés (règles explicites, pas de fausse IA autonome).
- Simulation d'ordres, frais estimés et journal CSV.
- Limites de risque configurables.
- Rapport quotidien exportable.
- Données de démonstration intégrées pour démarrer hors connexion.

## Données de marché
Le mode démo fonctionne immédiatement. Pour les données réelles, installer/configurer les fournisseurs décrits dans `config.py`.
Les données gratuites peuvent être retardées, incomplètes ou soumises à des limites. Ce projet ne constitue pas un conseil financier.

## Rapport à 7h30
Le bouton « Générer le rapport » produit un rapport à la demande. Pour un envoi/rapport automatique à 7h30, il faut laisser le programme actif sur un ordinateur/serveur et configurer une tâche planifiée. Aucun rapport n'est envoyé automatiquement par défaut.

## Sécurité
- Pas de connecteur de courtier.
- Pas de clés API de trading.
- Pas d'effet de levier.
- Pas d'argent réel.
- Le mode simulation est le seul mode disponible.
