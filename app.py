import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Retail Sales Analytics", page_icon="📊", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "retail_sales.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH, parse_dates=["Order_Date"])
    return data

df = load_data()

st.title("📊 Retail Sales Analytics Dashboard")
st.caption("Explore sales performance, product trends and regional business insights.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")
min_date, max_date = df["Order_Date"].min().date(), df["Order_Date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()),
                                 default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()),
                                    default=sorted(df["Category"].unique()))

filtered = df.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[
        (filtered["Order_Date"].dt.date >= date_range[0]) &
        (filtered["Order_Date"].dt.date <= date_range[1])
    ]
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
else:
    filtered = filtered.iloc[0:0]
if categories:
    filtered = filtered[filtered["Category"].isin(categories)]
else:
    filtered = filtered.iloc[0:0]

if filtered.empty:
    st.warning("No records match the selected filters. Please change your filters.")
    st.stop()

# KPI cards
revenue = filtered["Revenue"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
units = filtered["Quantity"].sum()
avg_order = revenue / orders if orders else 0

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Revenue", f"₹{revenue:,.0f}")
c2.metric("Total Profit", f"₹{profit:,.0f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Units Sold", f"{units:,}")
c5.metric("Average Order Value", f"₹{avg_order:,.0f}")

st.divider()

# Monthly sales trend
monthly = (filtered.set_index("Order_Date").resample("MS")["Revenue"].sum()
           .reset_index())
monthly["Month"] = monthly["Order_Date"].dt.strftime("%b %Y")
left, right = st.columns(2)
with left:
    st.subheader("Monthly Revenue Trend")
    fig = px.line(monthly, x="Month", y="Revenue", markers=True,
                  labels={"Revenue": "Revenue (₹)", "Month": "Month"})
    fig.update_layout(xaxis_tickangle=-35, margin=dict(t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Revenue by Category")
    cat_data = filtered.groupby("Category", as_index=False)["Revenue"].sum()
    fig = px.bar(cat_data, x="Category", y="Revenue", color="Category",
                 labels={"Revenue": "Revenue (₹)"}, text_auto=".2s")
    fig.update_layout(showlegend=False, margin=dict(t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Regional Revenue Share")
    region_data = filtered.groupby("Region", as_index=False)["Revenue"].sum()
    fig = px.pie(region_data, names="Region", values="Revenue", hole=0.45)
    fig.update_layout(margin=dict(t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Profit by Category")
    profit_data = filtered.groupby("Category", as_index=False)["Profit"].sum()
    fig = px.bar(profit_data, x="Category", y="Profit", color="Category",
                 labels={"Profit": "Profit (₹)"}, text_auto=".2s")
    fig.update_layout(showlegend=False, margin=dict(t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("🏆 Top 10 Products by Revenue")
top_products = (filtered.groupby("Product", as_index=False)["Revenue"].sum()
                .sort_values("Revenue", ascending=False).head(10))
fig = px.bar(top_products.sort_values("Revenue"), x="Revenue", y="Product",
             orientation="h", text_auto=".2s",
             labels={"Revenue": "Revenue (₹)"})
fig.update_layout(margin=dict(t=15, b=10))
st.plotly_chart(fig, use_container_width=True)

# Automatic insights
st.subheader("💡 Quick Business Insights")
best_category = cat_data.loc[cat_data["Revenue"].idxmax(), "Category"]
best_region = region_data.loc[region_data["Revenue"].idxmax(), "Region"]
best_product = top_products.iloc[0]["Product"] if not top_products.empty else "N/A"
margin = (profit / revenue * 100) if revenue else 0
i1, i2, i3 = st.columns(3)
i1.info(f"**Top category:** {best_category}")
i2.info(f"**Top region:** {best_region}")
i3.info(f"**Top product:** {best_product}")
st.write(f"Overall profit margin for the selected data is **{margin:.1f}%**.")

with st.expander("View filtered data"):
    st.dataframe(filtered.sort_values("Order_Date", ascending=False),
                 use_container_width=True, hide_index=True)
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("Download filtered data as CSV", csv,
                       "filtered_retail_sales.csv", "text/csv")

st.caption("Note: This project uses a generated sample retail dataset for learning and demonstration.")
