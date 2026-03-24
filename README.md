# 🛒 Projet E-Commerce — Segmentation Client & Prédiction du Churn

> Analyse complète d'un dataset e-commerce : nettoyage, feature engineering RFM, segmentation par clustering et prédiction du churn par classification.

---

## 📌 Objectifs

Ce projet répond à deux problématiques business concrètes :

1. **Segmenter les clients** en groupes homogènes pour adapter les actions marketing
2. **Prédire le churn** afin d'identifier les clients à risque avant qu'ils partent

---

## 📂 Dataset

- **Source** : [E-Commerce Dataset (UK Retail)](https://kaggle.com/datasets/carrie1/ecommerce-data)
- **Contenu** : Transactions d'une boutique e-commerce britannique (2010–2011)
- **Volume** : ~541 000 lignes, 8 colonnes
- **Format** : CSV (`ecommerce_data.csv`)

| Colonne | Description |
|---|---|
| `InvoiceNo` | Numéro de facture (commence par 'C' si annulation) |
| `StockCode` | Code produit |
| `Description` | Nom du produit |
| `Quantity` | Quantité achetée |
| `InvoiceDate` | Date et heure de la transaction |
| `UnitPrice` | Prix unitaire (£) |
| `CustomerID` | Identifiant client |
| `Country` | Pays du client |

---

## 🗺️ Plan du projet

```
1. Exploration du dataset brut
2. Nettoyage des données
3. Feature Engineering — Construction de la table client (RFM)
4. Segmentation par Clustering (K-Means)
5. Prédiction du Churn (Classification)
6. Conclusions métier
```

---

## 🔧 Stack technique

- **Python 3**
- `pandas`, `numpy` — manipulation des données
- `matplotlib`, `seaborn` — visualisation
- `scikit-learn` — clustering (K-Means) et classification (Random Forest, Gradient Boosting, Logistic Regression)

---

## 📊 Résultats clés

### Segmentation (K-Means, K=4)

| Segment | Profil | Action recommandée |
|---|---|---|
| **VIP** | Achat récent, fréquent, CA élevé | Programme fidélité premium, ventes privées |
| **Clients fidèles** | Achat régulier, panier moyen | Upsell, recommandations personnalisées |
| **Clients à risque** | Historique solide, inactifs récemment | Campagne de réactivation email |
| **Clients perdus** | Très inactifs, peu de valeur historique | Win-back avec forte remise ou exclusion des campagnes |

### Prédiction du Churn

- **Définition du churn** : absence d'achat depuis plus de 90 jours
- **Meilleur modèle** : Random Forest / Gradient Boosting
- **Métrique prioritaire** : AUC-ROC + Recall (classe churné)
- **Insight clé** : un faux négatif (churné non détecté) coûte plus cher qu'un faux positif → on privilégie le Recall

---

## 🚀 Lancer le projet

```bash
# Cloner le dépôt
git clone https://github.com/oulimataba22/ecommerce-churn-segmentation.git
cd ecommerce-churn-segmentation

# Installer les dépendances
pip install -r requirements.txt

# Lancer le notebook
jupyter notebook correction_ecommerce.ipynb
```

---

## 📁 Structure du projet

```
├── ecommerce.ipynb              # Notebook principal
├── ecommerce_data.csv           # Dataset 
├── requirements.txt             # Dépendances Python
└── README.md
```

---

## 💡 Points méthodologiques notables

- **Data leakage évité** : la variable `Recency` est exclue des features du modèle de churn car elle définit directement la cible
- **Transformation log1p** appliquée avant K-Means pour corriger l'asymétrie de Frequency et Monetary
- **Standardisation** obligatoire avant clustering (K-Means sensible aux échelles)
- **Baseline comparée** : Logistic Regression → Random Forest → Gradient Boosting
- **Classe déséquilibrée** gérée via `class_weight='balanced'`

---

## 👤 Auteur

**Oulimata BA** — [LinkedIn](https://www.linkedin.com/in/oulimata-ba-95b41a3a0/) · [GitHub](https://github.com/oulimataba22)