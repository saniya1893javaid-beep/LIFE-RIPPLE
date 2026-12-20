
import streamlit as st

from budget import calculate_budget
from goals import calculate_goal
from risk_monitor import analyze_risk
from validation import validate_finances
from ai_advisor import generate_advice

st.set_page_config(
    page_title="LIFE-RIPPLE",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 LIFE-RIPPLE")
st.caption("Understand Today. Prepare for Tomorrow.")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Budget Planner",
        "Future Goals",
        "Risk Monitor",
        "AI Financial Advisor"
    ]
)

if page == "Dashboard":

    st.header("Financial Overview")

    income = st.number_input(
        "Monthly Income (PKR)",
        min_value=1,
        value=100000
    )

    expenses = st.number_input(
        "Monthly Expenses (PKR)",
        min_value=0,
        value=75000
    )

    if st.button("Analyze Finances"):

        validation = validate_finances(income, expenses)
        result = calculate_budget(income, expenses)

        if validation["warning"]:
            st.warning(validation["warning"])

        c1, c2, c3 = st.columns(3)

        c1.metric("Income", f"Rs. {income:,.0f}")
        c2.metric("Expenses", f"Rs. {expenses:,.0f}")
        c3.metric("Savings", f"Rs. {result['savings']:,.0f}")

        st.metric(
            "Savings Rate",
            f"{result['savings_percentage']}%"
        )

        st.session_state["financial_data"] = result

elif page == "Budget Planner":

    st.header("Budget Planner")

    income = st.number_input("Monthly Income", min_value=1, value=100000)
    expenses = st.number_input("Monthly Expenses", min_value=0, value=75000)

    if st.button("Calculate Budget"):
        st.json(calculate_budget(income, expenses))

elif page == "Future Goals":

    st.header("Future Financial Goals")

    target = st.number_input("Target Amount", min_value=1, value=200000)
    current = st.number_input("Current Savings", min_value=0, value=50000)
    monthly = st.number_input("Monthly Contribution", min_value=0, value=10000)

    if st.button("Calculate Timeline"):
        st.json(calculate_goal(target, current, monthly))

elif page == "Risk Monitor":

    st.header("Financial Risk Monitor")

    income = st.number_input("Monthly Income", min_value=1, value=100000)
    expenses = st.number_input("Monthly Expenses", min_value=0, value=75000)
    inflation = st.slider("Illustrative Expense Increase (%)", 0, 50, 10)

    if st.button("Analyze Risk"):
        st.json(analyze_risk(income, expenses, inflation))

elif page == "AI Financial Advisor":

    st.header("AI Financial Advisor")

    data = st.session_state.get("financial_data")

    if data:

        if st.button("Generate AI Insights"):

            with st.spinner("Analyzing your financial information..."):
                advice = generate_advice(data)

            st.markdown(advice)

    else:
        st.info("First visit Dashboard and analyze your finances.")
