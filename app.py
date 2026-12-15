import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Amanah Invest | Shariah Robo-Advisor",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# CUSTOM STYLING
# -----------------------------------------------------------------------------
st.markdown("""
    <style>
    .main-header {
        font-size: 2.3rem;
        font-weight: 700;
        color: #0F5132;
        margin-bottom: 0.1rem;
    }
    .tagline {
        font-size: 1.15rem;
        font-style: italic;
        color: #495057;
        margin-bottom: 1rem;
    }
    .disclaimer-box {
        background-color: #FFF3CD;
        border-left: 5px solid #FFC107;
        padding: 12px 16px;
        border-radius: 4px;
        color: #664D03;
        font-size: 0.92rem;
        margin-top: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SIMULATED MARKET & SHARIAH SCREENING DATASET
# -----------------------------------------------------------------------------
@st.cache_data
def load_simulated_assets():
    data = [
        # Shariah-Screened Equities (PSX Simulated)
        {"Ticker": "SYS", "Asset_Name": "Systems Limited", "Asset_Class": "Shariah Equities",
         "Sector": "Technology & Communication", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 4.2, "Non_Permissible_Income_Pct": 0.8,
         "Dividend_Yield_Pct": 1.8, "Expected_Return_Pct": 16.5, "Volatility_Pct": 22.0},
        {"Ticker": "LUCK", "Asset_Name": "Lucky Cement Limited", "Asset_Class": "Shariah Equities",
         "Sector": "Cement & Construction", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 14.5, "Non_Permissible_Income_Pct": 1.9,
         "Dividend_Yield_Pct": 2.5, "Expected_Return_Pct": 15.0, "Volatility_Pct": 20.5},
        {"Ticker": "ENGRO", "Asset_Name": "Engro Corporation Limited", "Asset_Class": "Shariah Equities",
         "Sector": "Fertilizer & Conglomerate", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 22.0, "Non_Permissible_Income_Pct": 3.4,
         "Dividend_Yield_Pct": 7.5, "Expected_Return_Pct": 14.5, "Volatility_Pct": 18.0},
        {"Ticker": "MEBL", "Asset_Name": "Meezan Bank Limited", "Asset_Class": "Shariah Equities",
         "Sector": "Islamic Banking", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 0.0, "Non_Permissible_Income_Pct": 0.4,
         "Dividend_Yield_Pct": 6.8, "Expected_Return_Pct": 15.5, "Volatility_Pct": 19.0},
        # Non-Compliant Companies (For Screening Demonstration)
        {"Ticker": "CONV-BNK", "Asset_Name": "ABC Conventional Bank Ltd", "Asset_Class": "Excluded Equity",
         "Sector": "Conventional Interest Banking", "Prohibited_Activity": "Interest-Based Finance",
         "Debt_to_MktCap_Pct": 68.0, "Non_Permissible_Income_Pct": 89.0,
         "Dividend_Yield_Pct": 8.0, "Expected_Return_Pct": 13.0, "Volatility_Pct": 19.5},
        {"Ticker": "LEV-IND", "Asset_Name": "XYZ Heavy Leveraged Mills", "Asset_Class": "Excluded Equity",
         "Sector": "Textiles", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 41.5, "Non_Permissible_Income_Pct": 2.1,
         "Dividend_Yield_Pct": 3.0, "Expected_Return_Pct": 12.0, "Volatility_Pct": 24.0},
        {"Ticker": "INT-INC", "Asset_Name": "Delta Treasury Holdings", "Asset_Class": "Excluded Equity",
         "Sector": "Diversified Industrials", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 18.0, "Non_Permissible_Income_Pct": 7.6,
         "Dividend_Yield_Pct": 4.2, "Expected_Return_Pct": 11.5, "Volatility_Pct": 17.0},
        # Sukuk
        {"Ticker": "GOP-SUK", "Asset_Name": "GoP Ijarah Sukuk (3-Year)", "Asset_Class": "Sukuk",
         "Sector": "Sovereign Islamic Debt", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 0.0, "Non_Permissible_Income_Pct": 0.0,
         "Dividend_Yield_Pct": 11.5, "Expected_Return_Pct": 11.5, "Volatility_Pct": 4.5},
        {"Ticker": "KE-SUK", "Asset_Name": "K-Electric Islamic Sukuk", "Asset_Class": "Sukuk",
         "Sector": "Corporate Energy Sukuk", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 0.0, "Non_Permissible_Income_Pct": 0.0,
         "Dividend_Yield_Pct": 12.2, "Expected_Return_Pct": 12.2, "Volatility_Pct": 5.5},
        # Physical Gold / Commodity Exposure
        {"Ticker": "PMEX-GLD", "Asset_Name": "Shariah Physical Gold Allocation", "Asset_Class": "Gold",
         "Sector": "Precious Metals (Spot Allocated)", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 0.0, "Non_Permissible_Income_Pct": 0.0,
         "Dividend_Yield_Pct": 0.0, "Expected_Return_Pct": 10.5, "Volatility_Pct": 13.0},
        # Islamic Money Market Funds
        {"Ticker": "AMF-MM", "Asset_Name": "Al-Meezan Rozana Amdani / Islamic MMF", "Asset_Class": "Islamic Money Market",
         "Sector": "Wakalah / Murabaha Liquidity", "Prohibited_Activity": "None",
         "Debt_to_MktCap_Pct": 0.0, "Non_Permissible_Income_Pct": 0.0,
         "Dividend_Yield_Pct": 9.8, "Expected_Return_Pct": 9.8, "Volatility_Pct": 1.2},
    ]
    return pd.DataFrame(data)


def evaluate_shariah_compliance(df, max_debt_ratio=33.0, max_non_perm_income=5.0):
    """Applies business activity and financial ratio screening rules."""
    df = df.copy()
    statuses = []
    reasons = []
    for _, row in df.iterrows():
        if row["Prohibited_Activity"] != "None":
            statuses.append("Fail")
            reasons.append(f"Prohibited Sector: {row['Prohibited_Activity']}")
        elif row["Debt_to_MktCap_Pct"] >= max_debt_ratio:
            statuses.append("Fail")
            reasons.append(f"Interest Debt ({row['Debt_to_MktCap_Pct']}%) >= {max_debt_ratio}%")
        elif row["Non_Permissible_Income_Pct"] >= max_non_perm_income:
            statuses.append("Fail")
            reasons.append(f"Non-Permissible Income ({row['Non_Permissible_Income_Pct']}%) >= {max_non_perm_income}%")
        else:
            statuses.append("Pass")
            reasons.append("Compliant with Business & Financial Ratios")
    df["Shariah_Status"] = statuses
    df["Screening_Note"] = reasons
    return df


def determine_risk_profile(persona, horizon_years, risk_tolerance_score, income_stability):
    """Computes risk score and target asset allocation across 4 Shariah asset classes."""
    base_score = risk_tolerance_score * 10  # 10 to 50
    horizon_bonus = min(horizon_years * 2, 30)  # up to 30
    stability_map = {"High (Salaried)": 15, "Moderate (Mixed)": 10, "Variable (Self-Employed)": 5}
    total_score = base_score + horizon_bonus + stability_map.get(income_stability, 10)

    if total_score <= 42:
        profile = "Conservative"
        weights = {"Shariah Equities": 0.15, "Sukuk": 0.40, "Gold": 0.10, "Islamic Money Market": 0.35}
    elif total_score <= 68:
        profile = "Balanced"
        weights = {"Shariah Equities": 0.40, "Sukuk": 0.30, "Gold": 0.15, "Islamic Money Market": 0.15}
    else:
        profile = "Growth"
        weights = {"Shariah Equities": 0.65, "Sukuk": 0.15, "Gold": 0.12, "Islamic Money Market": 0.08}

    return total_score, profile, weights


# -----------------------------------------------------------------------------
# HEADER & SIDEBAR
# -----------------------------------------------------------------------------
st.markdown('<div class="main-header">🌙 Amanah Invest</div>', unsafe_allow_html=True)
st.markdown('<div class="tagline">“Invest with confidence. Grow with Shariah principles.”</div>', unsafe_allow_html=True)
st.write(
    "Amanah Invest is a Pakistan-focused **Shariah-Compliant Robo-Advisory & WealthTech** prototype. "
    "It automates investor risk profiling, constructs diversified Halal portfolios across Shariah-screened PSX equities, "
    "Sukuk, physical gold, and Islamic money market funds, screens financial ratios, and computes dividend purification."
)

with st.sidebar:
    st.header("👤 Investor Profile & Inputs")
    investor_name = st.text_input("Investor Name", value="Ahmed Raza")
    persona = st.selectbox(
        "Investor Persona",
        [
            "Early-Career Salaried Investor",
            "Family Savings Planner",
            "Small Business Owner / Self-Employed"
        ]
    )
    income_stability = st.selectbox(
        "Income Stability",
        ["High (Salaried)", "Moderate (Mixed)", "Variable (Self-Employed)"]
    )
    initial_investment = st.number_input(
        "Initial Investment (PKR)", min_value=10000, max_value=50000000, value=200000, step=10000
    )
    monthly_contribution = st.number_input(
        "Monthly Contribution (PKR)", min_value=0, max_value=2000000, value=15000, step=2500
    )
    horizon_years = st.slider("Investment Horizon (Years)", min_value=1, max_value=20, value=7)
    risk_tolerance = st.slider(
        "Risk Tolerance (1 = Very Low, 5 = High)", min_value=1, max_value=5, value=3
    )

# Input validation check
if initial_investment <= 0 and monthly_contribution <= 0:
    st.error("Please enter either a positive initial investment or a positive monthly contribution.")
    st.stop()

# Core calculations
assets_df = evaluate_shariah_compliance(load_simulated_assets())
compliant_df = assets_df[assets_df["Shariah_Status"] == "Pass"].copy()
risk_score, risk_profile, target_weights = determine_risk_profile(
    persona, horizon_years, risk_tolerance, income_stability
)

# -----------------------------------------------------------------------------
# NAVIGATION TABS (4 CLEARLY SEPARATED SECTIONS)
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 1. Robo-Advisory & Portfolio",
    "🕌 2. Shariah Screening & Purification",
    "💼 3. Platform Revenue Simulator",
    "🏛️ 4. Governance & Architecture"
])

# =============================================================================
# TAB 1: ROBO-ADVISORY & PORTFOLIO PROJECTION
# =============================================================================
with tab1:
    st.subheader(f"Personalized Portfolio Recommendation for {investor_name}")
    st.caption(f"Persona: {persona} | Computed Risk Score: {risk_score}/95")

    # Calculate class-level expected return & dividend yield from compliant assets
    class_stats = compliant_df.groupby("Asset_Class")[["Expected_Return_Pct", "Dividend_Yield_Pct", "Volatility_Pct"]].mean()
    expected_annual_return = sum(
        target_weights[ac] * class_stats.loc[ac, "Expected_Return_Pct"] for ac in target_weights
    )
    weighted_div_yield = sum(
        target_weights[ac] * class_stats.loc[ac, "Dividend_Yield_Pct"] for ac in target_weights
    )

    # Advisory fee rate (from Assignment 3: 0.75% annual AUM)
    advisory_fee_rate = 0.0075
    net_annual_return = (expected_annual_return / 100.0) - advisory_fee_rate

    # Compounding projection
    months = horizon_years * 12
    monthly_rate = net_annual_return / 12.0
    balance = initial_investment
    total_contributed = initial_investment
    yearly_records = [{"Year": 0, "Total_Invested_PKR": total_contributed, "Projected_Value_PKR": balance}]

    for m in range(1, months + 1):
        balance = balance * (1 + monthly_rate) + monthly_contribution
        total_contributed += monthly_contribution
        if m % 12 == 0:
            yearly_records.append({
                "Year": m // 12,
                "Total_Invested_PKR": round(total_contributed, 0),
                "Projected_Value_PKR": round(balance, 0)
            })

    proj_df = pd.DataFrame(yearly_records)
    final_value = proj_df["Projected_Value_PKR"].iloc[-1]
    estimated_gain = final_value - total_contributed

    # KPI Metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Risk Profile", risk_profile)
    c2.metric("Expected Gross Return", f"{expected_annual_return:.2f}% p.a.")
    c3.metric(f"Projected Value ({horizon_years} Yrs)", f"PKR {final_value:,.0f}")
    c4.metric("Estimated Net Profit", f"PKR {estimated_gain:,.0f}")

    col_left, col_right = st.columns([1, 1.3])

    with col_left:
        st.markdown("#### Target Halal Asset Allocation")
        alloc_rows = []
        for ac, w in target_weights.items():
            alloc_rows.append({
                "Asset Class": ac,
                "Target Weight (%)": round(w * 100, 1),
                "Initial Allocation (PKR)": round(initial_investment * w, 0),
                "Exp. Return (%)": round(class_stats.loc[ac, "Expected_Return_Pct"], 2)
            })
        alloc_df = pd.DataFrame(alloc_rows)
        st.dataframe(alloc_df, use_container_width=True, hide_index=True)

        fig1, ax1 = plt.subplots(figsize=(5, 3.6))
        colors = ["#0F5132", "#198754", "#D4AF37", "#6C757D"]
        ax1.pie(
            alloc_df["Target Weight (%)"],
            labels=alloc_df["Asset Class"],
            autopct="%1.1f%%",
            startangle=140,
            colors=colors,
            wedgeprops={"edgecolor": "white", "linewidth": 1.5}
        )
        ax1.set_title(f"{risk_profile} Portfolio Mix", fontsize=11, fontweight="bold")
        st.pyplot(fig1)

    with col_right:
        st.markdown("#### Wealth Growth Projection (Net of 0.75% Fee)")
        fig2, ax2 = plt.subplots(figsize=(6.5, 4.2))
        ax2.plot(proj_df["Year"], proj_df["Projected_Value_PKR"] / 1e6, marker="o", color="#0F5132", linewidth=2.5, label="Projected Portfolio Value")
        ax2.plot(proj_df["Year"], proj_df["Total_Invested_PKR"] / 1e6, linestyle="--", color="#6C757D", linewidth=2, label="Total Capital Contributed")
        ax2.fill_between(proj_df["Year"], proj_df["Total_Invested_PKR"] / 1e6, proj_df["Projected_Value_PKR"] / 1e6, color="#198754", alpha=0.15)
        ax2.set_xlabel("Investment Year")
        ax2.set_ylabel("Amount (PKR Millions)")
        ax2.set_title("Projected Shariah Portfolio Trajectory", fontsize=11, fontweight="bold")
        ax2.grid(True, linestyle=":", alpha=0.6)
        ax2.legend()
        st.pyplot(fig2)

        with st.expander("View Year-by-Year Projection Schedule"):
            st.dataframe(proj_df, use_container_width=True, hide_index=True)

# =============================================================================
# TAB 2: SHARIAH SCREENING & DIVIDEND PURIFICATION ENGINE
# =============================================================================
with tab2:
    st.subheader("Automated Shariah Screening & Dividend Purification")
    st.write(
        "Amanah Invest screens securities against two board-approved benchmarks: "
        "**(1) Prohibited Business Activities** (conventional banking, gambling, alcohol, tobacco, etc.) and "
        "**(2) Financial Ratios** (Interest-bearing debt < 33% of market cap and non-permissible income < 5% of total revenue)."
    )

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        debt_threshold = st.slider("Shariah Board Max Debt / Market Cap (%)", 20.0, 40.0, 33.0, 0.5)
    with col_s2:
        income_threshold = st.slider("Shariah Board Max Non-Permissible Income (%)", 1.0, 10.0, 5.0, 0.5)

    screened_df = evaluate_shariah_compliance(load_simulated_assets(), debt_threshold, income_threshold)
    st.dataframe(
        screened_df[[
            "Ticker", "Asset_Name", "Asset_Class", "Prohibited_Activity",
            "Debt_to_MktCap_Pct", "Non_Permissible_Income_Pct", "Shariah_Status", "Screening_Note"
        ]],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")
    st.markdown("#### Annual Dividend Purification Calculator")
    st.write(
        "When an otherwise compliant company earns a small incidental percentage of non-permissible income (< 5%), "
        "Amanah Invest calculates the exact portion of dividends that must be donated to charity (Tazkiyah)."
    )

    equity_holdings = screened_df[
        (screened_df["Asset_Class"] == "Shariah Equities") & (screened_df["Shariah_Status"] == "Pass")
    ].copy()

    equity_budget = initial_investment * target_weights["Shariah Equities"]
    if len(equity_holdings) > 0 and equity_budget > 0:
        per_stock_allocation = equity_budget / len(equity_holdings)
        equity_holdings["Allocated_PKR"] = round(per_stock_allocation, 2)
        equity_holdings["Est_Annual_Dividend_PKR"] = round(
            equity_holdings["Allocated_PKR"] * (equity_holdings["Dividend_Yield_Pct"] / 100.0), 2
        )
        equity_holdings["Purification_Charity_PKR"] = round(
            equity_holdings["Est_Annual_Dividend_PKR"] * (equity_holdings["Non_Permissible_Income_Pct"] / 100.0), 2
        )

        total_div = equity_holdings["Est_Annual_Dividend_PKR"].sum()
        total_purification = equity_holdings["Purification_Charity_PKR"].sum()

        m1, m2, m3 = st.columns(3)
        m1.metric("Shariah Equity Allocation", f"PKR {equity_budget:,.0f}")
        m2.metric("Estimated Annual Dividends", f"PKR {total_div:,.2f}")
        m3.metric("Recommended Charity Purification", f"PKR {total_purification:,.2f}")

        st.dataframe(
            equity_holdings[[
                "Ticker", "Asset_Name", "Allocated_PKR", "Dividend_Yield_Pct",
                "Non_Permissible_Income_Pct", "Est_Annual_Dividend_PKR", "Purification_Charity_PKR"
            ]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No passing Shariah equities available under current threshold settings.")

# =============================================================================
# TAB 3: REVENUE MODEL & UNIT ECONOMICS SIMULATOR
# =============================================================================
with tab3:
    st.subheader("Amanah Invest Unit Economics & Revenue Simulation")
    st.write(
        "Amanah Invest uses a transparent, fee-based revenue model (annual AUM advisory fee + optional premium reporting) "
        "rather than interest spreads or hidden commissions. Default values reflect the Assignment 3 unit economics benchmark."
    )

    r_col1, r_col2, r_col3 = st.columns(3)
    with r_col1:
        active_users = st.number_input("Simulated Active Investors", min_value=100, max_value=500000, value=5000, step=500)
        avg_aum = st.number_input("Average Portfolio AUM per User (PKR)", min_value=50000, max_value=10000000, value=200000, step=25000)
    with r_col2:
        fee_pct = st.slider("Annual Advisory Fee (% of AUM)", 0.25, 2.00, 0.75, 0.05)
        premium_adoption_pct = st.slider("Premium Plan Adoption (%)", 0, 100, 15, 5)
        premium_fee_pkr = st.number_input("Annual Premium Reporting Fee (PKR)", min_value=0, max_value=10000, value=1000, step=250)
    with r_col3:
        tech_cost_user = st.number_input("Tech, Hosting & Market Data Cost / User (PKR)", min_value=0, value=400, step=50)
        ops_cost_user = st.number_input("Customer Support & Ops Cost / User (PKR)", min_value=0, value=350, step=50)
        shariah_comp_cost_user = st.number_input("Compliance, Audit & Shariah Board / User (PKR)", min_value=0, value=300, step=50)

    # Per-user calculations
    aum_rev_per_user = avg_aum * (fee_pct / 100.0)
    prem_rev_per_user = premium_fee_pkr * (premium_adoption_pct / 100.0)
    gross_rev_per_user = aum_rev_per_user + prem_rev_per_user
    total_cost_per_user = tech_cost_user + ops_cost_user + shariah_comp_cost_user
    net_contrib_per_user = gross_rev_per_user - total_cost_per_user

    # Platform totals
    total_aum = active_users * avg_aum
    total_gross_rev = active_users * gross_rev_per_user
    total_direct_cost = active_users * total_cost_per_user
    total_contribution = active_users * net_contrib_per_user

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Platform AUM", f"PKR {total_aum / 1e6:,.1f}M")
    k2.metric("Gross Revenue / User", f"PKR {gross_rev_per_user:,.0f}/yr")
    k3.metric("Net Contribution / User", f"PKR {net_contrib_per_user:,.0f}/yr")
    k4.metric("Platform Annual Contribution", f"PKR {total_contribution / 1e6:,.2f}M")

    unit_table = pd.DataFrame([
        {"Line Item": "Annual Advisory Fee Revenue (AUM %)", "Per User (PKR)": aum_rev_per_user, "Platform Total (PKR)": aum_rev_per_user * active_users},
        {"Line Item": "Optional Premium Reporting Revenue", "Per User (PKR)": prem_rev_per_user, "Platform Total (PKR)": prem_rev_per_user * active_users},
        {"Line Item": "Less: Tech, Hosting & Data Cost", "Per User (PKR)": -tech_cost_user, "Platform Total (PKR)": -tech_cost_user * active_users},
        {"Line Item": "Less: Customer Support & Operations", "Per User (PKR)": -ops_cost_user, "Platform Total (PKR)": -ops_cost_user * active_users},
        {"Line Item": "Less: Compliance, Audit & Shariah Board", "Per User (PKR)": -shariah_comp_cost_user, "Platform Total (PKR)": -shariah_comp_cost_user * active_users},
        {"Line Item": "Estimated Contribution Before Overhead & Tax", "Per User (PKR)": net_contrib_per_user, "Platform Total (PKR)": total_contribution},
    ])
    st.dataframe(unit_table, use_container_width=True, hide_index=True)

# =============================================================================
# TAB 4: GOVERNANCE, ECOSYSTEM & REGULATORY ROADMAP
# =============================================================================
with tab4:
    st.subheader("Platform Workflow, Stakeholders & SECP Regulatory Framework")

    workflow_df = pd.DataFrame([
        {"Step": "1. Registration & KYC", "Action": "Digital onboarding, CNIC biometric/KYC verification & AML checks.", "Responsible Party": "User & KYC Partner"},
        {"Step": "2. Risk & Goal Profiling", "Action": "Assess income stability, time horizon, goals & loss tolerance.", "Responsible Party": "Amanah Invest Engine"},
        {"Step": "3. Shariah Screening", "Action": "Filter PSX equities, Sukuk, gold & Islamic MMFs via board-approved rules.", "Responsible Party": "Screening Engine & Shariah Board"},
        {"Step": "4. Portfolio Construction", "Action": "Recommend diversified Halal portfolio weights tailored to risk profile.", "Responsible Party": "Amanah Invest Algorithm"},
        {"Step": "5. Funding & Execution", "Action": "User authorizes deposit via banking partners; licensed brokers/AMCs execute.", "Responsible Party": "Licensed AMC / Broker / CDC"},
        {"Step": "6. Monitoring & Rebalancing", "Action": "Continuous drift checks and quarterly Shariah ratio re-verification.", "Responsible Party": "Amanah Invest & User Consent"},
        {"Step": "7. Dividend Purification", "Action": "Compute non-permissible income ratio and suggest charity donation.", "Responsible Party": "Purification Module & User"},
    ])
    st.table(workflow_df)

    st.markdown("#### Regulatory & Compliance Alignment (Pakistan)")
    st.markdown("""
    - **Primary Regulator:** Securities and Exchange Commission of Pakistan (**SECP**) under the **NBFC and Notified Entities Regulations, 2008** (updated Jan 2026) and **Shariah Governance Regulations, 2023**.
    - **Custody & Execution:** Client assets and funds are held through SECP-licensed Asset Management Companies (AMCs), brokers, and the Central Depository Company (**CDC**) rather than held directly on the platform's balance sheet.
    - **Independent Shariah Oversight:** An independent Shariah Supervisory Board approves screening thresholds, borderline sector treatment, and annual Shariah audit reports.
    """)

# -----------------------------------------------------------------------------
# MANDATORY EDUCATIONAL DISCLAIMER
# -----------------------------------------------------------------------------
st.markdown("""
<div class="disclaimer-box">
    <strong>Educational Prototype Disclaimer:</strong> Amanah Invest is a proposed academic fintech concept and educational prototype developed for coursework in <em>Financial Innovation and Technology</em>. 
    All financial figures, asset returns, screening metrics, and projections are simulated for demonstration purposes only and do not constitute licensed financial, investment, legal, or Shariah advice. 
    Amanah Invest is not currently a licensed NBFC, investment adviser, or asset management company.
</div>
""", unsafe_allow_html=True)
