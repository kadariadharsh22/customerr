from pathlib import Path
import pandas as pd
import streamlit as st

# -----------------------------
# Streamlit page configuration
# -----------------------------
st.set_page_config(
    page_title="Customer Shopping Behavior Analysis",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Render something immediately. This also makes deployment problems easier to spot.
st.title("🛍️ Customer Shopping Behavior Analysis")
st.caption("RETAIL INTELLIGENCE / CUSTOMER SHOPPING ANALYSIS")

BASE_DIR = Path(__file__).resolve().parent

# All project files are kept in the repository root.
# Streamlit Cloud therefore reads the dataset from this exact path.
CLEANED_DATA_PATH = BASE_DIR / "cleaned_customer_shopping_behavior.csv"
RAW_DATA_PATH = BASE_DIR / "customer_shopping_behavior.csv"

REQUIRED_COLUMNS = {
    "purchase_amount",
    "category",
    "item_purchased",
    "subscription_status",
}


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names and numeric fields used by the dashboard."""
    df = df.copy()
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(sorted(missing))
        )

    for column in ["purchase_amount", "review_rating", "age"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    if "purchase_amount" in df.columns:
        df["purchase_amount"] = df["purchase_amount"].fillna(0)

    if "review_rating" in df.columns:
        if "category" in df.columns:
            category_median = df.groupby("category")["review_rating"].transform("median")
            df["review_rating"] = df["review_rating"].fillna(category_median)
        median_rating = df["review_rating"].median()
        df["review_rating"] = df["review_rating"].fillna(
            0 if pd.isna(median_rating) else median_rating
        )

    return df


@st.cache_data(show_spinner=False)
def load_default_csv(path: str) -> pd.DataFrame:
    return clean_dataframe(pd.read_csv(path))


def load_uploaded_csv(uploaded_file) -> pd.DataFrame:
    return clean_dataframe(pd.read_csv(uploaded_file))


def find_dataset():
    # Prefer the cleaned dataset; fall back to the raw dataset.
    if CLEANED_DATA_PATH.is_file():
        return CLEANED_DATA_PATH
    if RAW_DATA_PATH.is_file():
        return RAW_DATA_PATH
    return None


def money(value) -> str:
    return f"${value:,.2f}"


# -----------------------------
# Load data
# -----------------------------
with st.sidebar:
    st.header("📁 Data Source")
    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

try:
    if uploaded_file is not None:
        df = load_uploaded_csv(uploaded_file)
        source = f"Uploaded: {uploaded_file.name}"
    else:
        dataset_path = find_dataset()
        if dataset_path is None:
            st.error(
                "Dataset not found. Add `cleaned_customer_shopping_behavior.csv` "
                "to the repository root."
            )
            st.info(
                "Expected files in the repository root: "
                "cleaned_customer_shopping_behavior.csv or customer_shopping_behavior.csv"
            )
            st.stop()
        df = load_default_csv(str(dataset_path))
        source = f"Default dataset: {dataset_path.name}"
except Exception as exc:
    st.error(f"Unable to load the dataset: {exc}")
    st.stop()

# -----------------------------
# Sidebar filters
# -----------------------------
st.sidebar.header("🔎 Filters")


def select_options(column):
    if column not in df.columns:
        return ["All"]
    values = sorted(df[column].dropna().astype(str).unique().tolist())
    return ["All"] + values


category = st.sidebar.selectbox("Category", select_options("category"))
gender = st.sidebar.selectbox("Gender", select_options("gender"))
season = st.sidebar.selectbox("Season", select_options("season"))

filtered = df.copy()

for column, selected in (
    ("category", category),
    ("gender", gender),
    ("season", season),
):
    if selected != "All" and column in filtered.columns:
        filtered = filtered[filtered[column].astype(str) == selected]

# -----------------------------
# KPI cards
# -----------------------------
total_revenue = filtered["purchase_amount"].sum()
average_purchase = filtered["purchase_amount"].mean() if not filtered.empty else 0
average_rating = (
    filtered["review_rating"].mean()
    if "review_rating" in filtered.columns and not filtered.empty
    else 0
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("TOTAL REVENUE", money(total_revenue))
k2.metric("AVERAGE PURCHASE", money(average_purchase))
k3.metric("AVERAGE RATING", f"{average_rating:.2f}")
k4.metric("PURCHASES", f"{len(filtered):,}")

st.caption(f"{source} • Showing {len(filtered):,} of {len(df):,} rows")

# -----------------------------
# Charts
# -----------------------------
left, right = st.columns(2)

with left:
    st.subheader("📊 Revenue by Category")
    category_sales = (
        filtered.groupby("category")["purchase_amount"]
        .sum()
        .sort_values(ascending=False)
    )
    if category_sales.empty:
        st.info("No data matches the selected filters.")
    else:
        st.bar_chart(category_sales)

with right:
    st.subheader("👥 Customer Type Distribution")
    subscription = filtered["subscription_status"].astype(str).str.strip().str.lower()
    subscribed = int(subscription.isin(["yes", "true", "1", "subscribed"]).sum())
    non_subscribed = int(len(filtered) - subscribed)
    subscription_data = pd.Series(
        {"Regular Customers": subscribed, "New Customers": non_subscribed}
    )
    st.bar_chart(subscription_data)

# -----------------------------
# Top products
# -----------------------------
st.subheader("🏆 Top 10 Products")

if filtered.empty:
    st.info("No products match the selected filters.")
else:
    products = (
        filtered.groupby("item_purchased")["purchase_amount"]
        .agg(Orders="count", Revenue="sum", Average_Purchase="mean")
        .sort_values("Revenue", ascending=False)
        .head(10)
        .reset_index()
        .rename(columns={"item_purchased": "Product"})
    )
    products["Revenue"] = products["Revenue"].round(2)
    products["Average_Purchase"] = products["Average_Purchase"].round(2)
    st.dataframe(products, use_container_width=True, hide_index=True)

# -----------------------------
# Data preview + download
# -----------------------------
with st.expander("📋 Dataset Preview"):
    st.write(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    st.dataframe(filtered.head(100), use_container_width=True, hide_index=True)

st.download_button(
    "⬇️ Download Filtered CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_customer_shopping_behavior.csv",
    mime="text/csv",
)

st.divider()
st.caption("Customer Shopping Behavior Analysis • Streamlit")
