# 🛒 Projet E-Commerce — Segmentation Client, Prédiction du Churn & Dashboard Interactif

> Analyse complète d'un dataset e-commerce : nettoyage, feature engineering RFM, segmentation par clustering, prédiction du churn par classification — et visualisation interactive via une application Streamlit.

---

## 📌 Objectifs

Ce projet répond à trois problématiques business concrètes :

1. **Segmenter les clients** en groupes homogènes pour adapter les actions marketing
2. **Prédire le churn** afin d'identifier les clients à risque avant qu'ils partent
3. **Visualiser les insights** via un dashboard interactif accessible à un profil non-technique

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
6. Dashboard interactif Streamlit
7. Conclusions métier
```

---

## 🔧 Stack technique

- **Python 3**
- `pandas`, `numpy` — manipulation des données
- `matplotlib`, `seaborn` — visualisation statique
- `plotly` — visualisation interactive
- `scikit-learn` — clustering (K-Means) et classification (Random Forest, Gradient Boosting, Logistic Regression)
- `streamlit` — dashboard interactif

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

## 📈 Dashboard Streamlit

Le dashboard offre une interface interactive pour explorer les données sans avoir à ouvrir le notebook.

### Pages disponibles

| Page | Contenu |
|---|---|
| **Vue d'ensemble** | KPIs globaux (CA, commandes, clients, produits) + revenu mensuel + répartition par pays |
| **Tendances temporelles** | Revenu cumulatif, activité par jour de semaine, évolution du panier moyen |
| **Produits** | Top produits par revenu et quantité, matrice prix × volume |
| **Clients (RFM)** | Segmentation automatique Champion / Loyal / À risque / Inactif + tableau de scoring |
| **Géographie** | Carte choroplèthe interactive, comparaison multi-pays |

### Fonctionnalités

- Filtres globaux par **période** et **pays** (sidebar)
- Tous les graphiques se mettent à jour instantanément
- Cache des données avec `@st.cache_data` pour des performances optimales sur 540K lignes

### Lancer le dashboard

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
streamlit run ecommerce_dashboard.py
```

---

## 🚀 Lancer le projet complet

```bash
# Cloner le dépôt
git clone https://github.com/oulimataba22/ecommerce-churn-segmentation.git
cd ecommerce-churn-segmentation

# Installer les dépendances
pip install -r requirements.txt

# Lancer le notebook d'analyse
jupyter notebook correction_ecommerce.ipynb

# Lancer le dashboard interactif
streamlit run ecommerce_dashboard.py
```

---

## 📁 Structure du projet

```
├── correction_ecommerce.ipynb   # Notebook principal (analyse complète)
├── ecommerce_dashboard.py       # Application Streamlit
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
- **Cache Streamlit** (`@st.cache_data`) pour éviter de recharger 540K lignes à chaque interaction

---

## 👤 Auteur

**Oulimata BA** — [LinkedIn](https://www.linkedin.com/in/oulimata-ba-95b41a3a0/) · [GitHub](https://github.com/oulimataba22)