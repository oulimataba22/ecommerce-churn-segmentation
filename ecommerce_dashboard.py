"""
E-Commerce Dashboard - Application Streamlit
=============================================
Lancer avec : streamlit run ecommerce_dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Configuration de la page ──────────────────────────────────────────────────
st.set_page_config(
    page_title="E-Commerce Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS personnalisé ──────────────────────────────────────────────────────────
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .metric-card h2 { font-size: 2rem; margin: 0; }
    .metric-card p  { font-size: 0.9rem; margin: 0; opacity: 0.9; }
    .sidebar-title  { font-size: 1.2rem; font-weight: bold; color: #764ba2; }
</style>
""", unsafe_allow_html=True)


# ── Chargement des données ────────────────────────────────────────────────────
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin1")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], infer_datetime_format=True)
    df["Revenue"]     = df["Quantity"] * df["UnitPrice"]
    df["YearMonth"]   = df["InvoiceDate"].dt.to_period("M").astype(str)
    df["Month"]       = df["InvoiceDate"].dt.month_name()
    df["DayOfWeek"]   = df["InvoiceDate"].dt.day_name()
    # Filtrer les retours (quantité négative) et les prix aberrants
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
    return df


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="sidebar-title">🛒 E-Commerce Dashboard</p>', unsafe_allow_html=True)
    st.markdown("---")

    data_path = st.text_input(
        "📂 Chemin vers le fichier CSV",
        value="ecommerce_data.csv",
        help="Chemin relatif ou absolu vers votre fichier CSV",
    )

    try:
        df = load_data(data_path)
        st.success(f"✅ {len(df):,} lignes chargées")
    except FileNotFoundError:
        st.error("❌ Fichier introuvable. Vérifiez le chemin.")
        st.stop()

    st.markdown("---")
    st.markdown("**🗓 Période**")
    min_date = df["InvoiceDate"].min().date()
    max_date = df["InvoiceDate"].max().date()
    date_range = st.date_input(
        "Filtrer par date",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    st.markdown("**🌍 Pays**")
    countries = ["Tous"] + sorted(df["Country"].unique().tolist())
    selected_country = st.selectbox("Sélectionner un pays", countries)

    st.markdown("---")
    page = st.radio(
        "📊 Navigation",
        ["Vue d'ensemble", "Tendances temporelles", "Produits", "Clients", "Géographie"],
    )

# ── Filtres ───────────────────────────────────────────────────────────────────
filtered = df.copy()
if len(date_range) == 2:
    filtered = filtered[
        (filtered["InvoiceDate"].dt.date >= date_range[0]) &
        (filtered["InvoiceDate"].dt.date <= date_range[1])
    ]
if selected_country != "Tous":
    filtered = filtered[filtered["Country"] == selected_country]


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — VUE D'ENSEMBLE
# ══════════════════════════════════════════════════════════════════════════════
if page == "Vue d'ensemble":
    st.title("📊 Vue d'ensemble")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("💰 Chiffre d'affaires", f"£{filtered['Revenue'].sum():,.0f}")
    with col2:
        st.metric("🧾 Commandes", f"{filtered['InvoiceNo'].nunique():,}")
    with col3:
        st.metric("👥 Clients uniques", f"{filtered['CustomerID'].nunique():,}")
    with col4:
        st.metric("📦 Produits uniques", f"{filtered['StockCode'].nunique():,}")

    st.markdown("---")

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("📈 Revenu mensuel")
        monthly = (
            filtered.groupby("YearMonth")["Revenue"]
            .sum()
            .reset_index()
            .rename(columns={"Revenue": "Revenu"})
        )
        fig = px.bar(
            monthly, x="YearMonth", y="Revenu",
            color_discrete_sequence=["#764ba2"],
            template="plotly_white",
        )
        fig.update_layout(xaxis_title="Mois", yaxis_title="Revenu (£)", margin=dict(t=10))
        st.plotly_chart(fig, use_container_width=True)

    with col_right:
        st.subheader("🌍 Répartition par pays (Top 10)")
        top_countries = (
            filtered.groupby("Country")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )
        fig2 = px.pie(
            top_countries, values="Revenue", names="Country",
            color_discrete_sequence=px.colors.sequential.Purpor,
            template="plotly_white",
        )
        fig2.update_traces(textposition="inside", textinfo="percent+label")
        fig2.update_layout(margin=dict(t=10))
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("📋 Données brutes (aperçu)")
    st.dataframe(filtered.head(200), use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — TENDANCES TEMPORELLES
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Tendances temporelles":
    st.title("📅 Tendances temporelles")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Revenu cumulatif dans le temps")
        daily = (
            filtered.groupby(filtered["InvoiceDate"].dt.date)["Revenue"]
            .sum()
            .cumsum()
            .reset_index()
        )
        daily.columns = ["Date", "Revenu cumulatif"]
        fig = px.area(daily, x="Date", y="Revenu cumulatif",
                      color_discrete_sequence=["#667eea"], template="plotly_white")
        fig.update_layout(margin=dict(t=10))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Commandes par jour de la semaine")
        day_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        dow = (
            filtered.groupby("DayOfWeek")["InvoiceNo"]
            .nunique()
            .reindex(day_order)
            .reset_index()
        )
        dow.columns = ["Jour", "Commandes"]
        fig2 = px.bar(dow, x="Jour", y="Commandes",
                      color_discrete_sequence=["#764ba2"], template="plotly_white")
        fig2.update_layout(margin=dict(t=10))
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Évolution mensuelle : commandes & revenu moyen par commande")
    monthly2 = filtered.groupby("YearMonth").agg(
        Commandes=("InvoiceNo", "nunique"),
        Revenu=("Revenue", "sum"),
    ).reset_index()
    monthly2["Panier moyen"] = monthly2["Revenu"] / monthly2["Commandes"]

    fig3 = make_subplots(specs=[[{"secondary_y": True}]])
    fig3.add_trace(
        go.Bar(x=monthly2["YearMonth"], y=monthly2["Commandes"],
               name="Commandes", marker_color="#667eea"),
        secondary_y=False,
    )
    fig3.add_trace(
        go.Scatter(x=monthly2["YearMonth"], y=monthly2["Panier moyen"],
                   name="Panier moyen (£)", mode="lines+markers",
                   line=dict(color="#e05c5c", width=2)),
        secondary_y=True,
    )
    fig3.update_layout(template="plotly_white", margin=dict(t=10))
    fig3.update_yaxes(title_text="Nb commandes", secondary_y=False)
    fig3.update_yaxes(title_text="Panier moyen (£)", secondary_y=True)
    st.plotly_chart(fig3, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — PRODUITS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Produits":
    st.title("📦 Analyse Produits")

    n_top = st.slider("Nombre de produits à afficher", 5, 30, 10)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader(f"Top {n_top} produits par revenu")
        top_rev = (
            filtered.groupby("Description")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(n_top)
            .reset_index()
        )
        fig = px.bar(top_rev, x="Revenue", y="Description", orientation="h",
                     color_discrete_sequence=["#764ba2"], template="plotly_white")
        fig.update_layout(yaxis=dict(autorange="reversed"), margin=dict(t=10))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader(f"Top {n_top} produits par quantité vendue")
        top_qty = (
            filtered.groupby("Description")["Quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(n_top)
            .reset_index()
        )
        fig2 = px.bar(top_qty, x="Quantity", y="Description", orientation="h",
                      color_discrete_sequence=["#667eea"], template="plotly_white")
        fig2.update_layout(yaxis=dict(autorange="reversed"), margin=dict(t=10))
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Matrice prix unitaire vs quantité (scatter)")
    product_scatter = (
        filtered.groupby("Description").agg(
            Quantite=("Quantity", "sum"),
            Prix_moyen=("UnitPrice", "mean"),
            Revenu=("Revenue", "sum"),
        ).reset_index()
    )
    fig3 = px.scatter(
        product_scatter.head(200),
        x="Prix_moyen", y="Quantite", size="Revenu",
        color="Revenu", hover_name="Description",
        color_continuous_scale="Purpor",
        template="plotly_white",
        labels={"Prix_moyen": "Prix unitaire moyen (£)", "Quantite": "Quantité totale"},
    )
    fig3.update_layout(margin=dict(t=10))
    st.plotly_chart(fig3, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — CLIENTS (RFM)
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Clients":
    st.title("👥 Analyse Clients — RFM")
    st.info("**RFM** = Recency (dernière commande), Frequency (nb commandes), Monetary (dépense totale)")

    snapshot_date = filtered["InvoiceDate"].max()

    rfm = (
        filtered.groupby("CustomerID")
        .agg(
            Recency  =("InvoiceDate",  lambda x: (snapshot_date - x.max()).days),
            Frequency=("InvoiceNo",    "nunique"),
            Monetary =("Revenue",      "sum"),
        )
        .reset_index()
    )

    # Score RFM (quintiles 1–5)
    rfm["R_score"] = pd.qcut(rfm["Recency"],   5, labels=[5,4,3,2,1]).astype(int)
    rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
    rfm["M_score"] = pd.qcut(rfm["Monetary"].rank(method="first"),  5, labels=[1,2,3,4,5]).astype(int)
    rfm["RFM_Score"] = rfm["R_score"] + rfm["F_score"] + rfm["M_score"]

    def segment(score):
        if score >= 13: return "Champion"
        elif score >= 10: return "Loyal"
        elif score >= 7: return "À risque"
        else: return "Inactif"

    rfm["Segment"] = rfm["RFM_Score"].apply(segment)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Répartition des segments clients")
        seg_count = rfm["Segment"].value_counts().reset_index()
        seg_count.columns = ["Segment", "Clients"]
        fig = px.pie(seg_count, values="Clients", names="Segment",
                     color_discrete_sequence=["#667eea","#764ba2","#e05c5c","#f5a623"],
                     template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Revenu total par segment")
        seg_rev = rfm.groupby("Segment")["Monetary"].sum().reset_index()
        fig2 = px.bar(seg_rev, x="Segment", y="Monetary",
                      color_discrete_sequence=["#764ba2"], template="plotly_white",
                      labels={"Monetary": "Revenu total (£)"})
        fig2.update_layout(margin=dict(t=10))
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Distribution RFM (Recency vs Monetary)")
    fig3 = px.scatter(rfm, x="Recency", y="Monetary", color="Segment",
                      size="Frequency", hover_data=["CustomerID"],
                      color_discrete_map={
                          "Champion": "#667eea", "Loyal": "#764ba2",
                          "À risque": "#f5a623", "Inactif": "#e05c5c",
                      },
                      template="plotly_white",
                      labels={"Recency": "Recency (jours)", "Monetary": "Dépense totale (£)"})
    fig3.update_layout(margin=dict(t=10))
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Tableau RFM")
    st.dataframe(rfm.sort_values("RFM_Score", ascending=False).head(500), use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 5 — GÉOGRAPHIE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Géographie":
    st.title("🌍 Analyse Géographique")

    geo = (
        filtered.groupby("Country")
        .agg(
            Revenu=("Revenue", "sum"),
            Commandes=("InvoiceNo", "nunique"),
            Clients=("CustomerID", "nunique"),
        )
        .reset_index()
        .sort_values("Revenu", ascending=False)
    )

    metric = st.selectbox("Métrique à afficher", ["Revenu", "Commandes", "Clients"])

    st.subheader(f"Carte mondiale — {metric}")
    fig = px.choropleth(
        geo, locations="Country", locationmode="country names",
        color=metric,
        color_continuous_scale="Purpor",
        template="plotly_white",
        labels={metric: metric},
    )
    fig.update_layout(margin=dict(t=10, b=0, l=0, r=0), geo=dict(showframe=False))
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top 15 pays")
        fig2 = px.bar(
            geo.head(15), x=metric, y="Country", orientation="h",
            color_discrete_sequence=["#764ba2"], template="plotly_white",
        )
        fig2.update_layout(yaxis=dict(autorange="reversed"), margin=dict(t=10))
        st.plotly_chart(fig2, use_container_width=True)

    with col2:
        st.subheader("Panier moyen par pays (Top 15)")
        geo["Panier_moyen"] = geo["Revenu"] / geo["Commandes"]
        fig3 = px.bar(
            geo.head(15), x="Panier_moyen", y="Country", orientation="h",
            color_discrete_sequence=["#667eea"], template="plotly_white",
            labels={"Panier_moyen": "Panier moyen (£)"},
        )
        fig3.update_layout(yaxis=dict(autorange="reversed"), margin=dict(t=10))
        st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Tableau récapitulatif pays")
    geo["Panier_moyen"] = geo["Revenu"] / geo["Commandes"]
    geo["Revenu"] = geo["Revenu"].map("£{:,.0f}".format)
    geo["Panier_moyen"] = geo["Panier_moyen"].map("£{:,.2f}".format)
    st.dataframe(geo, use_container_width=True)