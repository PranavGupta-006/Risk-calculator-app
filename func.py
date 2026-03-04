import sys
import time
import pandas as pd
import streamlit as st

st.title("Risk Management Analysis Tool")

data = pd.read_csv("1.csv")
num_entries = len(data)

count1 = 0
count2 = 0
count3 = 0
count4 = 0
count5 = 0

box = st.text_input("Enter User ID  or punch ALL for all users: ")
user = box.strip().upper()

if user == "ALL":

    results = []
    for index, row in data.iterrows():

        user = row["user_id"]

        st.subheader(f"User ID : {user}")
        st.subheader("\nExpense Ratio")

        monthly_expense = int(data[data["user_id"] == user]["monthly_expenses"].iloc[0])
        monthly_income = int(data[data["user_id"] == user]["monthly_income"].iloc[0])

        expratio = monthly_expense / monthly_income
        st.write(f"Expense Ratio (%): ",expratio)

        if expratio < 0.5:
            st.success(f"Expense Risk : Low")
        elif expratio <= 0.75:
            st.warning(f"Expense Risk : Moderate")
        else:
            st.error(f"Expense Risk : High")

        st.subheader("\nDebt to Income Ratio")

        monthly_debt = int(data[data["user_id"] == user]["monthly_debt"].iloc[0])
        dti = (monthly_debt / monthly_income) * 100

        st.write(f"DTI (%): ",dti)

        if dti <= 36:
            st.success(f"DTI Risk : Very Low")
        elif dti <= 43:
            st.success(f"DTI Risk : Low")
        elif dti <= 50:
            st.error(f"DTI Risk : High")
        else:
            st.error(f"DTI Risk : Very High")

        st.subheader("\nEmergency Fund Coverage")

        emergency_fund = int(data[data["user_id"] == user]["emergency_fund"].iloc[0])
        emrcov = emergency_fund / monthly_expense

        st.write("Emergency Months :", emrcov)

        if emrcov <= 3:
           st.error(f"Emergency Fund Coverage Risk : High")
        elif emrcov < 6:
            st.warning(f"Emergency Fund Coverage Risk : Moderate")
        else:
            st.success(f"Emergency Fund Coverage Risk : Low")


        st.subheader("\nSavings Adequacy")

        total_savings = int(data[data["user_id"] == user]["total_savings"].iloc[0])
        savratio = total_savings / (12 * monthly_income)

        st.write("Savings Ratio :", savratio)

        if savratio < 0.25:
            st.error(f"Savings Adequacy Risk : Very High")
        elif savratio < 0.5:
            st.error(f"Savings Adequacy Risk : High")
        elif savratio < 1.0:
            st.warning(f"Savings Adequacy Risk : Moderate")
        elif savratio < 2.0:
            st.success(f"Savings Adequacy Risk : Low")
        else:
            st.success(f"Savings Adequacy Risk : Very Low")

        orsk = (expratio * 0.30 + dti * 0.25 + emrcov * 0.25 + savratio * 0.20)

        st.subheader("\nOverall Potfolio Risk")
        st.write("Overall Risk : ",orsk)

        if orsk >= 4.0:
            ors = "Very High"
            st.error(f"Overall Risk To Potfolio : Very High")
            count1 = count1 + 1
        elif orsk >= 3.0:
            ors = "High"
            st.error(f"Overall Risk To Potfolio : High")
            count2 = count2 + 1
        elif orsk >= 2.0:
            ors = "Moderate"
            st.warning(f"Overall Risk To Potfolio : Moderate")
            count3 = count3 + 1
        elif orsk >= 1.5:
            ors = "Low"
            st.success(f"Overall Risk To Potfolio : Low")
            count4 = count4 + 1
        else:
            ors = "Very Low"
            st.success(f"Overall Risk To Potfolio : Very Low")
            count5 = count5 + 1

        st.write("------------------------------------------------")

        results.append({"UID": user,"Overall Risk": ors})

    st.write("\nStatistics : ")
    count = pd.DataFrame({"Risk": ["HIGH RISK", "MEDIUM-HIGH RISK", "MEDIUM RISK", "LOW RISK", "VERY LOW RISK"],"Count": [count1, count2, count3, count4, count5]})
    st.bar_chart(count.set_index("Risk"))

    st.write("\nRisk Analysis Conducted for ", len(results), "users")
    
    choice = st.button("Show CSV")

    if choice:
        exp = pd.DataFrame(results)
        exp.to_csv("Report.csv", index=False)
        df = pd.read_csv("Report.csv")
        sf = st.dataframe = df
        sf
        st.write("CSV has been Generated Down Below")

else:
    numbers = ""
    for ch in user:
        if ch.isdigit():
            numbers += ch

    if numbers == "":
        st.write("Invalid input: no numeric ID found")
        sys.exit(1)

    user_number = int(numbers)

    if user_number < 1 or user_number > num_entries:
        st.write(f"Invalid user number: {user_number}")
        st.write(f"Valid range: 1 to {num_entries}")
        sys.exit(1)    

    st.write("\nYou selected SINGLE USER mode")
    st.write("User selected:", user)

    st.write("\nExpense Ratio")

    monthly_expense = int(data[data["user_id"] == user]["monthly_expenses"].iloc[0])
    monthly_income = int(data[data["user_id"] == user]["monthly_income"].iloc[0])

    expratio = monthly_expense / monthly_income
    st.write("Expense Ratio:", expratio)

    if expratio < 0.5:
        expense_risk = "LOW"
    elif expratio <= 0.75:
        expense_risk = "MODERATE"
    else:
        expense_risk = "HIGH"

    st.write("Expense Risk :", expense_risk)

    st.write("\nDebt-to-Income Ratio")

    monthly_debt = int(data[data["user_id"] == user]["monthly_debt"].iloc[0])
    dti = (monthly_debt / monthly_income) * 100

    st.write("DTI (%):", dti)

    if dti <= 36:
        dti_risk = "VERY LOW"
    elif dti <= 43:
        dti_risk = "LOW"
    elif dti <= 50:
        dti_risk = "HIGH"
    else:
        dti_risk = "VERY HIGH"

    st.write("DTI Risk :", dti_risk)

    st.write("\nEmergency Fund Coverage")

    emergency_fund = int(data[data["user_id"] == user]["emergency_fund"].iloc[0])
    emrcov = emergency_fund / monthly_expense

    st.write("Emergency Months :", emrcov)

    if emrcov <= 3:
        emergency_risk = "HIGH"
    elif emrcov < 6:
        emergency_risk = "MODERATE"
    else:
        emergency_risk = "LOW"

    st.write("Emergency Risk :", emergency_risk)

    st.write("\nSavings Adequacy")

    total_savings = int(data[data["user_id"] == user]["total_savings"].iloc[0])
    savratio = total_savings / (12 * monthly_income)

    st.write("Savings Ratio :", savratio)

    if savratio < 0.25:
        savings_risk = "VERY HIGH"
    elif savratio < 0.5:
        savings_risk = "HIGH"
    elif savratio < 1.0:
        savings_risk = "MODERATE"
    elif savratio < 2.0:
        savings_risk = "LOW"
    else:
        savings_risk = "VERY LOW"

    st.write("Savings Risk :", savings_risk)

    orsk = (expratio * 0.30 + dti * 0.25 + emrcov * 0.25 + savratio * 0.20)

    st.write("\nOverall Potfolio Risk")
    st.write("Overall Risk : ",orsk)

    if orsk >= 4.0:
        ors = "HIGH"
    elif orsk >= 3.0:
        ors = "MEDIUM-HIGH"
    elif orsk >= 2.0:
        ors = "MEDIUM"
    elif orsk >= 1.5:
        ors = "LOW"
    else:
        ors = "VERY LOW"

    st.write("Overall Risk to Potfolio : ", ors)



