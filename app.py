import re
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Expense Analyzer", layout="wide")

# Privacy note shown to every user
st.info(
    "Privacy: your file is read into memory only for this session. "
    "It is not saved to disk or a database. "
    "Do not upload real statements to a public link unless you trust the host."
)

st.title("Expense Analyzer")
st.write("Upload a CSV of bank or UPI transactions to see where your money goes.")

# Keyword rules: category -> keywords (matched case-insensitively in the description)
CATEGORY_RULES = {
    "Food": ["swiggy", "zomato", "restaurant", "cafe", "hotel", "dominos", "kfc", "mcdonald"],
    "Groceries": ["bigbasket", "blinkit", "zepto", "dmart", "grocery", "supermarket"],
    "Travel": ["uber", "ola", "rapido", "irctc", "metro", "petrol", "fuel", "fastag"],
    "Shopping": ["amazon", "flipkart", "myntra", "meesho", "ajio"],
    "Bills & Utilities": ["electricity", "water bill", "gas", "broadband", "airtel", "jio", "recharge", "bsnl"],
    "Entertainment": ["netflix", "spotify", "prime video", "hotstar", "bookmyshow", "youtube"],
    "Health": ["pharmacy", "medical", "hospital", "apollo", "clinic", "medplus"],
    "Transfers": ["upi", "transfer", "neft", "imps"],
}


def categorize(description: str) -> str:
    text = str(description).lower()
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in text:
                return category
    return "Other"


def clean_amount(value) -> float:
    # Handles values like "1,250.00", "Rs. 450", "450 Dr"
    text = str(value)
    number = re.sub(r"[^0-9.\-]", "", text)
    try:
        return abs(float(number))
    except ValueError:
        return float("nan")


uploaded = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded is None:
    st.caption("No file yet? Download the sample file from the project and upload it here.")
    st.stop()

try:
    raw = pd.read_csv(uploaded)
except Exception as error:
    st.error(f"Could not read this file as CSV: {error}")
    st.stop()

st.subheader("1. Match your columns")
columns = list(raw.columns)
col_date = st.selectbox("Date column", columns, index=0)
col_desc = st.selectbox("Description column", columns, index=min(1, len(columns) - 1))
col_amount = st.selectbox("Amount column", columns, index=min(2, len(columns) - 1))

df = pd.DataFrame({
    "date": pd.to_datetime(raw[col_date], dayfirst=True, errors="coerce"),
    "description": raw[col_desc].astype(str),
    "amount": raw[col_amount].apply(clean_amount),
})
df = df.dropna(subset=["date", "amount"])
df["category"] = df["description"].apply(categorize)

if df.empty:
    st.error("No valid rows found. Check that the date and amount columns are correct.")
    st.stop()

st.subheader("2. Check and edit categories")
edited = st.data_editor(
    df,
    column_config={
        "category": st.column_config.SelectboxColumn(
            "category", options=sorted(set(list(CATEGORY_RULES.keys()) + ["Other"]))
        )
    },
    use_container_width=True,
    num_rows="fixed",
    key="editor",
)

edited["month"] = edited["date"].dt.to_period("M").astype(str)

st.subheader("3. Results")
col1, col2, col3 = st.columns(3)
col1.metric("Total spent", f"{edited['amount'].sum():,.2f}")
col2.metric("Transactions", len(edited))
col3.metric("Months covered", edited["month"].nunique())

left, right = st.columns(2)
with left:
    st.markdown("**Spending by category**")
    by_category = edited.groupby("category")["amount"].sum().sort_values(ascending=False)
    st.bar_chart(by_category)

with right:
    st.markdown("**Spending by month**")
    by_month = edited.groupby("month")["amount"].sum()
    st.line_chart(by_month)

st.download_button(
    "Download categorized CSV",
    data=edited.to_csv(index=False).encode("utf-8"),
    file_name="categorized_expenses.csv",
    mime="text/csv",
)
