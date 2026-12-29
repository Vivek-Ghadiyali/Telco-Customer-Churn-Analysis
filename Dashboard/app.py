
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TELCO | Churn Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BG = "#0B1220"
PANEL = "#111C2E"
BORDER = "#243249"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
TEAL = "#2DD4BF"
BLUE = "#38BDF8"
PURPLE = "#A78BFA"
CORAL = "#FB7185"


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');


/* HIDE STREAMLIT DEPLOY BUTTON */
/* Hide remaining deploy button styling if present */
[data-testid="stDeployButton"],
[data-testid="stAppDeployButton"],
.stDeployButton {
    display: none !important;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0B1220;
    color: #F1F5F9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

[data-testid="stSidebar"] {
    background: #0E192A;
    border-right: 1px solid #243249;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

[data-testid="stMetric"] {
    background: #111C2E;
    border: 1px solid #243249;
    padding: 19px 20px;
    border-radius: 13px;
    min-height: 125px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8;
    font-size: 13px;
}

[data-testid="stMetricValue"] {
    color: #F1F5F9;
    font-weight: 700;
}

[data-testid="stMetricDelta"] {
    font-size: 12px;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #CBD5E1;
}

.stCaption {
    color: #94A3B8;
}

div[data-testid="stPlotlyChart"] {
    background: #111C2E;
    border: 1px solid #243249;
    border-radius: 13px;
    padding: 10px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #243249;
    border-radius: 12px;
}

.stButton > button,
.stDownloadButton > button {
    background: #123D43;
    color: #5EEAD4;
    border: 1px solid #23635F;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #17615C;
    color: white;
    border-color: #2DD4BF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 100%;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: #111C2E;
    border: 1px solid #243249;
    border-radius: 10px;
    padding: 12px 15px;
    margin: 0;
    width: 100%;
    min-height: 46px;
    transition: all 0.2s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1A2B40;
    border-color: #2DD4BF;
    transform: translateX(3px);
}

/* Highlight selected navigation item */

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: #123D43;
    border: 1px solid #2DD4BF;
    box-shadow: inset 3px 0 0 #2DD4BF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    color: #E2E8F0;
    font-weight: 600;
    font-size: 13px;
    margin: 0;
}

/* Hide default radio circles */

[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
    display: none;
}

hr {
    border-color: #243249;
}

[data-testid="stSelectbox"],
[data-testid="stMultiSelect"] {
    color: #F1F5F9;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 7px 2px 22px 2px;
}

.brand-icon {
    width: 43px;
    height: 43px;
    border-radius: 12px;
    background: linear-gradient(135deg, #0F766E, #164E63);
    display: flex;
    align-items: center;
    justify-content: center;
    border: 1px solid #2DD4BF;
}

.brand-name {
    color: #F8FAFC;
    font-size: 22px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand-sub {
    color: #94A3B8;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: -2px;
}

.hero {
    background: linear-gradient(110deg, #14283A, #102D35 65%, #152A40);
    border: 1px solid #28515A;
    border-radius: 16px;
    padding: 26px 30px;
    margin-bottom: 22px;
}

.hero-tag {
    color: #5EEAD4;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-title {
    color: #F8FAFC;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.hero-desc {
    color: #A9BBCB;
    font-size: 14px;
    margin-top: 6px;
}

.section-label {
    color: #F1F5F9;
    font-size: 18px;
    font-weight: 700;
    margin: 20px 0 12px 0;
}

.small-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.insight-card {
    background: #111C2E;
    border: 1px solid #243249;
    border-left: 3px solid #2DD4BF;
    padding: 16px 18px;
    border-radius: 10px;
    margin-bottom: 10px;
}

.insight-card p {
    margin: 4px 0 0 0;
    color: #CBD5E1;
    font-size: 13px;
}




[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    line-height: 1.5;
}

[data-testid="stSidebar"] hr {
    margin-top: 18px;
    margin-bottom: 18px;
    border-color: #243249;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA
# =========================================================

@st.cache_data
def load_data():
    path = (
        Path(__file__).resolve().parent.parent
        / "Dataset"
        / "Customer_Churn.csv"
    )

    data = pd.read_csv(path)

    data["TotalCharges"] = pd.to_numeric(
        data["TotalCharges"], errors="coerce"
    )

    data["MonthlyCharges"] = pd.to_numeric(
        data["MonthlyCharges"], errors="coerce"
    )

    data["tenure"] = pd.to_numeric(
        data["tenure"], errors="coerce"
    )

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Dataset loading failed: {error}")
    st.stop()


# =========================================================
# PLOTLY THEME
# =========================================================

def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        font=dict(
            family="DM Sans",
            color=TEXT,
            size=12
        ),
        title_font=dict(size=16, color=TEXT),
        height=height,
        margin=dict(l=25, r=25, t=60, b=35),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=MUTED)
        ),
        hoverlabel=dict(
            bgcolor="#17263B",
            font_color=TEXT
        )
    )

    fig.update_xaxes(
        gridcolor="#243249",
        zerolinecolor="#243249"
    )

    fig.update_yaxes(
        gridcolor="#243249",
        zerolinecolor="#243249"
    )

    return fig


# =========================================================
# SIDEBAR BRANDING
# =========================================================

st.sidebar.markdown("""
<div class="brand">
    <div class="brand-icon">
        <svg width="27" height="27" viewBox="0 0 32 32"
             fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M5 24V17M13 24V10M21 24V5M29 24V13"
                  stroke="#5EEAD4" stroke-width="3.5"
                  stroke-linecap="round"/>
            <path d="M4 27H29" stroke="#CCFBF1"
                  stroke-width="2" stroke-linecap="round"/>
        </svg>
    </div>
    <div>
        <div class="brand-name">TELCO.</div>
        <div class="brand-sub">CHURN INTELLIGENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown(
    '<div class="small-label">NAVIGATION</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Dashboard Sections",
    [
        "Overview",
        "Churn Drivers",
        "Revenue Insights",
        "Customer Explorer"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    '<div class="small-label">FILTER CUSTOMERS</div>',
    unsafe_allow_html=True
)

contracts = sorted(df["Contract"].dropna().unique())
internet_services = sorted(df["InternetService"].dropna().unique())
payments = sorted(df["PaymentMethod"].dropna().unique())

contract_filter = st.sidebar.multiselect(
    "Contract Type",
    contracts,
    default=contracts
)

internet_filter = st.sidebar.multiselect(
    "Internet Service",
    internet_services,
    default=internet_services
)

payment_filter = st.sidebar.multiselect(
    "Payment Method",
    payments,
    default=payments
)

churn_filter = st.sidebar.multiselect(
    "Customer Status",
    ["Yes", "No"],
    default=["Yes", "No"],
    format_func=lambda x: "Churned" if x == "Yes" else "Retained"
)

st.sidebar.markdown("---")

if st.sidebar.button("Reset all filters", use_container_width=True):
    st.rerun()

filtered = df[
    df["Contract"].isin(contract_filter)
    & df["InternetService"].isin(internet_filter)
    & df["PaymentMethod"].isin(payment_filter)
    & df["Churn"].isin(churn_filter)
].copy()

st.sidebar.caption(
    f"{len(filtered):,} of {len(df):,} customers selected"
)


# =========================================================
# COMMON METRICS
# =========================================================

total = len(filtered)
churned = int((filtered["Churn"] == "Yes").sum())
retained = int((filtered["Churn"] == "No").sum())

rate = churned / total * 100 if total else 0

monthly_total = filtered["MonthlyCharges"].sum()

churn_charges = filtered.loc[
    filtered["Churn"] == "Yes",
    "MonthlyCharges"
].sum()

churn_share = (
    churn_charges / monthly_total * 100
    if monthly_total else 0
)


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">TELECOM CUSTOMER ANALYTICS / 2026</div>
    <div class="hero-title">Customer Churn Intelligence</div>
    <div class="hero-desc">
        Explore customer behaviour, understand churn patterns
        and identify key business insights.
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "Overview":

    st.markdown(
        '<div class="section-label">Performance Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Customers",
        f"{total:,}",
        help="Customers matching the selected filters."
    )

    c2.metric(
        "Churned Customers",
        f"{churned:,}",
        help="Customers who discontinued the service."
    )

    c3.metric(
        "Churn Rate",
        f"{rate:.2f}%",
        help="Churned customers divided by total selected customers."
    )

    c4.metric(
        "Monthly Charges",
        f"₹{monthly_total:,.0f}",
        help="Sum of monthly charges for selected customers."
    )

    st.markdown(
        '<div class="section-label">Customer Behaviour</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        churn_dist = (
            filtered["Churn"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Customers")
        )

        fig = px.pie(
            churn_dist,
            names="Status",
            values="Customers",
            hole=0.68,
            color="Status",
            color_discrete_map={
                "Yes": CORAL,
                "No": TEAL
            },
            title="Customer Retention vs Churn"
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(line=dict(color=PANEL, width=3))
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        contract_data = (
            filtered.groupby("Contract")
            .agg(
                Customers=("customerID", "count"),
                Churned=("Churn", lambda x: (x == "Yes").sum())
            )
            .reset_index()
        )

        contract_data["Churn Rate"] = (
            contract_data["Churned"]
            / contract_data["Customers"] * 100
        )

        fig = px.bar(
            contract_data,
            x="Contract",
            y="Churn Rate",
            color="Contract",
            text=contract_data["Churn Rate"].map(
                lambda x: f"{x:.1f}%"
            ),
            color_discrete_sequence=[TEAL, BLUE, PURPLE],
            title="Churn Rate by Contract"
        )

        fig.update_layout(showlegend=False)
        fig.update_traces(textposition="outside")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown(
        '<div class="section-label">Tenure Distribution</div>',
        unsafe_allow_html=True
    )

    fig = px.histogram(
        filtered,
        x="tenure",
        color="Churn",
        nbins=35,
        barmode="overlay",
        opacity=0.82,
        color_discrete_map={
            "Yes": CORAL,
            "No": TEAL
        },
        title="Customer Tenure and Churn Distribution"
    )

    fig.update_layout(
        xaxis_title="Tenure (Months)",
        yaxis_title="Number of Customers"
    )

    st.plotly_chart(
        style_chart(fig, 380),
        use_container_width=True
    )

    st.markdown(
        '<div class="section-label">Key Observations</div>',
        unsafe_allow_html=True
    )

    if not filtered.empty:
        st.markdown(f"""
        <div class="insight-card">
            <b>Churn Overview</b>
            <p>{churned:,} out of {total:,} selected customers have churned,
            representing a churn rate of {rate:.2f}%.</p>
        </div>
        <div class="insight-card">
            <b>Monthly Charges Associated with Churn</b>
            <p>₹{churn_charges:,.2f} in monthly charges are associated
            with the selected churned customers.</p>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# CHURN DRIVERS PAGE
# =========================================================

elif page == "Churn Drivers":

    st.markdown(
        '<div class="section-label">Explore Churn Patterns</div>',
        unsafe_allow_html=True
    )

    feature = st.selectbox(
        "Choose a customer attribute",
        [
            "Contract",
            "InternetService",
            "PaymentMethod",
            "TechSupport",
            "OnlineSecurity",
            "SeniorCitizen",
            "Partner",
            "Dependents",
            "PaperlessBilling"
        ]
    )

    group = (
        filtered.groupby(feature, dropna=False)
        .agg(
            Customers=("customerID", "count"),
            Churned=("Churn", lambda x: (x == "Yes").sum())
        )
        .reset_index()
    )

    group["Churn Rate"] = (
        group["Churned"] / group["Customers"] * 100
    )

    fig = px.bar(
        group.sort_values("Churn Rate", ascending=False),
        x=feature,
        y="Churn Rate",
        color="Churn Rate",
        color_continuous_scale=["#2DD4BF", "#38BDF8", "#FB7185"],
        text=group.sort_values(
            "Churn Rate", ascending=False
        )["Churn Rate"].map(lambda x: f"{x:.1f}%"),
        hover_data=["Customers", "Churned"],
        title=f"Churn Rate by {feature}"
    )

    fig.update_traces(textposition="outside")
    fig.update_layout(coloraxis_showscale=False)

    st.plotly_chart(
        style_chart(fig, 430),
        use_container_width=True
    )

    st.markdown(
        '<div class="section-label">Segment Details</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        group.sort_values("Churn Rate", ascending=False),
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        '<div class="section-label">Tenure vs Monthly Charges</div>',
        unsafe_allow_html=True
    )

    scatter = px.scatter(
        filtered,
        x="tenure",
        y="MonthlyCharges",
        color="Churn",
        color_discrete_map={
            "Yes": CORAL,
            "No": TEAL
        },
        hover_data=["Contract", "InternetService", "PaymentMethod"],
        opacity=0.65,
        title="Customer Distribution: Tenure and Monthly Charges"
    )

    st.plotly_chart(
        style_chart(scatter, 430),
        use_container_width=True
    )


# =========================================================
# REVENUE INSIGHTS PAGE
# =========================================================

elif page == "Revenue Insights":

    st.markdown(
        '<div class="section-label">Revenue Exposure Analysis</div>',
        unsafe_allow_html=True
    )

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "Total Monthly Charges",
        f"₹{monthly_total:,.2f}"
    )

    r2.metric(
        "Charges Associated with Churn",
        f"₹{churn_charges:,.2f}"
    )

    r3.metric(
        "Churn-Associated Share",
        f"{churn_share:.2f}%"
    )

    st.caption(
        "Churn-associated charges are not confirmed accounting losses."
    )

    st.markdown(
        '<div class="section-label">Monthly Charges by Customer Status</div>',
        unsafe_allow_html=True
    )

    revenue_data = (
        filtered.groupby("Churn")
        .agg(
            MonthlyCharges=("MonthlyCharges", "sum")
        )
        .reset_index()
    )

    revenue_data["Status"] = revenue_data["Churn"].map(
        {"Yes": "Churned", "No": "Retained"}
    )

    fig = px.bar(
        revenue_data,
        x="Status",
        y="MonthlyCharges",
        color="Status",
        color_discrete_map={
            "Churned": CORAL,
            "Retained": TEAL
        },
        title="Monthly Charges Associated with Each Group"
    )

    fig.update_traces(
        texttemplate="₹%{y:,.2f}",
        textposition="outside",
        hovertemplate="%{x}<br>Monthly Charges: ₹%{y:,.2f}<extra></extra>"
    )

    fig.update_layout(
        yaxis_title="Monthly Charges (₹)",
        xaxis_title="",
        showlegend=False
    )

    st.plotly_chart(
        style_chart(fig, 400),
        use_container_width=True
    )

    st.markdown(
        '<div class="section-label">Revenue Exposure by Contract</div>',
        unsafe_allow_html=True
    )

    contract_revenue = (
        filtered[filtered["Churn"] == "Yes"]
        .groupby("Contract")
        .agg(
            MonthlyCharges=("MonthlyCharges", "sum"),
            Customers=("customerID", "count")
        )
        .reset_index()
    )

    fig = px.bar(
        contract_revenue,
        x="Contract",
        y="MonthlyCharges",
        color="Contract",
        color_discrete_sequence=[TEAL, BLUE, PURPLE],
        hover_data=["Customers"],
        title="Churn-Associated Monthly Charges by Contract"
    )

    fig.update_traces(
        texttemplate="₹%{y:,.2f}",
        textposition="outside",
        hovertemplate="%{x}<br>Monthly Charges: ₹%{y:,.2f}<extra></extra>"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(fig, 400),
        use_container_width=True
    )


# =========================================================
# CUSTOMER EXPLORER PAGE
# =========================================================

elif page == "Customer Explorer":

    st.markdown(
        '<div class="section-label">Customer Database Explorer</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "Search Customer ID",
        placeholder="Enter a customer ID..."
    )

    explore = filtered.copy()

    if search:
        explore = explore[
            explore["customerID"].str.contains(
                search, case=False, na=False
            )
        ]

    tenure_range = st.slider(
        "Tenure Range (Months)",
        min_value=0,
        max_value=72,
        value=(0, 72)
    )

    explore = explore[
        explore["tenure"].between(
            tenure_range[0], tenure_range[1]
        )
    ]

    st.write(f"**{len(explore):,} customers found**")

    st.dataframe(
        explore,
        use_container_width=True,
        hide_index=True,
        height=500
    )

    st.download_button(
        "Download Customer Data",
        data=explore.to_csv(index=False).encode("utf-8"),
        file_name="customer_churn_filtered.csv",
        mime="text/csv",
        use_container_width=False
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; padding:10px 0;">
        <div style="color:#5EEAD4; font-weight:800;
                    letter-spacing:2px;">TELCO.</div>
        <div style="color:#64748B; font-size:11px;">
            CUSTOMER CHURN INTELLIGENCE
            &nbsp; • &nbsp; EXPLORATORY DATA ANALYSIS
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
