import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.set_page_config(page_title="💰 AI Personal Finance Advisor", layout="centered")

st.title("💰 AI Personal Finance Advisor")
st.write("Get an AI-powered savings prediction and personalized financial tips!")

# Load model
model = joblib.load("finance_model.joblib")

# Input form
with st.form("finance_form"):
    income = st.number_input("Monthly Income (₹)", min_value=5000, step=1000)
    rent = st.number_input("Monthly Rent (₹)", min_value=0, step=500)
    food = st.number_input("Food Expenses (₹)", min_value=0, step=500)
    shopping = st.number_input("Shopping Expenses (₹)", min_value=0, step=500)
    entertainment = st.number_input("Entertainment (₹)", min_value=0, step=500)
    bills = st.number_input("Bills (Electricity, Water, etc.) (₹)", min_value=0, step=500)
    investments = st.number_input("Current Investments (₹)", min_value=0, step=500)
    goal = st.number_input("Savings Goal (₹)", min_value=0, step=1000)
    submitted = st.form_submit_button("Predict Savings")

if submitted:
    data = pd.DataFrame({
        'Income': [income],
        'Rent': [rent],
        'Food': [food],
        'Shopping': [shopping],
        'Entertainment': [entertainment],
        'Bills': [bills],
        'Investments': [investments]
    })

    predicted_savings = model.predict(data)[0]
    predicted_savings = max(0, min(predicted_savings, income))  # keep realistic
    st.success(f"💸 Predicted Monthly Savings: ₹{predicted_savings:.2f}")

    total_spent = rent + food + shopping + entertainment + bills
    spend_ratio = total_spent / income

    # General spending health
    st.subheader("📊 Personalized Financial Advice:")
    if spend_ratio > 0.8:
        st.warning("⚠️ You're spending over 80% of your income. Let's see where to cut back.")
    elif spend_ratio > 0.6:
        st.info("🙂 Good balance, but you can save a bit more by trimming small expenses.")
    else:
        st.success("💚 Excellent! You’re saving efficiently. Keep it up!")

    # ✅ Ideal ratios for comparison (excluding investments)
    ideal_ratios = {
        'Rent': 0.30,           # 30%
        'Food': 0.15,           # 15%
        'Shopping': 0.10,       # 10%
        'Entertainment': 0.05,  # 5%
        'Bills': 0.10           # 10%
    }

    expenses = {
        'Rent': rent,
        'Food': food,
        'Shopping': shopping,
        'Entertainment': entertainment,
        'Bills': bills
    }

    # Analyze overspending (ignore investments)
    st.write("### 🔍 Expense Breakdown & Recommendations")
    overspent = {}
    for category, amount in expenses.items():
        ideal_spend = ideal_ratios[category] * income
        if amount > ideal_spend:
            overspent[category] = amount - ideal_spend

    if overspent:
        st.error("🚨 You’re overspending in these areas:")
        for cat, extra in overspent.items():
            reduce_target = extra * 0.8  # suggest reducing by 80% of the overspend
            st.write(f"- **{cat}**: ₹{extra:.2f} over ideal — try cutting down by around ₹{reduce_target:.0f}.")
    else:
        st.success("🎯 All your spending categories are healthy!")

    # Investment advice (positive framing)
    if investments < 0.1 * income:
        st.info("💡 Tip: Try investing at least 10% of your income monthly to build wealth.")
    elif investments < 0.3 * income:
        st.success("📈 Good! You’re maintaining a healthy investment ratio.")
    else:
        st.success("🚀 Excellent! You’re investing strongly — that’s a smart move.")

    # Goal tracking
    if goal > 0:
        months_needed = goal / predicted_savings if predicted_savings > 0 else None
        if months_needed:
            st.write(f"🎯 Estimated time to reach goal: **{months_needed:.1f} months**")
        else:
            st.warning("⚠️ Increase savings or reduce expenses to reach your goal sooner.")

    # Expense charts
    st.write("### 💹 Expense Breakdown")
    labels = ['Rent', 'Food', 'Shopping', 'Entertainment', 'Bills', 'Investments']
    values = [rent, food, shopping, entertainment, bills, investments]

    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct='%1.1f%%')
    st.pyplot(fig)

    # Comparison chart
    st.write("### 📉 Spending vs Ideal Ratios")
    ideal_ratios_full = {**ideal_ratios, 'Investments': 0.10}
    fig2, ax2 = plt.subplots()
    ax2.bar(labels, [v / income for v in values], label="Your Spending", alpha=0.7)
    ax2.plot(labels, list(ideal_ratios_full.values()), color="red", marker="o", label="Ideal Ratio")
    ax2.set_ylabel("Fraction of Income")
    ax2.legend()
    st.pyplot(fig2)
