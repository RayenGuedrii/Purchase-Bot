# Purchase Bot

Bot Python (Playwright) qui surveille la disponibilité d'un billet ou d'un produit sur des sites de billetterie tunisiens et l'ajoute au panier dès qu'il redevient disponible. **Le paiement reste manuel.**

## Sites pris en charge

| Module | Site |
|---|---|
| `sites/teskerti.py` | teskerti.tn (utilisé par `main.py`) |
| `sites/abonnementesperance.py` | abonnementesperance.com (détection de la page de paiement incluse) |

## Fonctionnement

1. Ouvre la page du produit dans un vrai navigateur (Chromium visible).
2. Vérifie si la page affiche « épuisé / sold out / indisponible… ».
3. Si indisponible : attend `poll_interval_seconds` puis recharge.
4. Si disponible : sélectionne la quantité, clique sur « Ajouter au panier » et laisse le navigateur ouvert pour finir la commande à la main.

> Le bot ne saisit et ne stocke jamais d'informations de carte bancaire.

## Installation

```bash
python -m venv venv
venv\Scripts\activate        # Linux/macOS : source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## Configuration — `config.json`

```json
{
  "site": "teskerti",
  "product_url": "https://teskerti.tn/evenement/...",
  "quantity": 2,
  "poll_interval_seconds": 3
}
```

## Utilisation

```bash
python main.py
```

Sous Windows, vous pouvez aussi double-cliquer sur `start.cmd` (active le `venv` puis lance le bot).

## Structure

```
Purchase-bot/
├── main.py          # Boucle principale
├── config.json      # URL, quantité, intervalle
├── start.cmd        # Lanceur Windows
└── sites/           # Un module par site
```

## Technologies

Python 3 · Playwright
