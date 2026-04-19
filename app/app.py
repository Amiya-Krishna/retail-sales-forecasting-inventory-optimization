import streamlit as st
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
from reportlab.platypus import Image
import matplotlib.pyplot as plt

st.set_page_config(page_title="Retail Dashboard", layout="wide")

# ---------------- STYLE ----------------
st.markdown("""
<style>
.big-title {
    font-size:32px !important;
    font-weight:700;
    color:#00C2FF;
}
.card {
    background-color:#1A1F2B;
    padding:20px;
    border-radius:10px;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    forecast = pd.read_csv("outputs/forecast.csv")
    inventory = pd.read_csv("outputs/inventory.csv")
    forecast["date"] = pd.to_datetime(forecast["date"])
    return forecast, inventory

forecast_df, inventory_df = load_data()


def generate_pdf(df, item_id):
    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(Paragraph(f"Retail Report - Item {item_id}", styles['Title']))
    elements.append(Spacer(1, 10))

    # Summary
    avg_sales = round(df["qty_sold"].mean(), 2)
    avg_forecast = round(df["forecast"].mean(), 2)

    elements.append(Paragraph(f"Average Sales: {avg_sales}", styles['Normal']))
    elements.append(Paragraph(f"Average Forecast: {avg_forecast}", styles['Normal']))
    elements.append(Spacer(1, 10))

    # ---------------- CHART ----------------
    img_buffer = BytesIO()

    plt.figure(figsize=(6,3))
    plt.plot(df["date"].tail(20), df["qty_sold"].tail(20), label="Actual")
    plt.plot(df["date"].tail(20), df["forecast"].tail(20), label="Forecast")
    plt.legend()
    plt.title("Sales vs Forecast")
    plt.xticks(rotation=45)

    plt.savefig(img_buffer, format="png", bbox_inches="tight")
    plt.close()

    img_buffer.seek(0)

    elements.append(Image(img_buffer, width=400, height=200))
    elements.append(Spacer(1, 10))

    # ---------------- TABLE ----------------
    table_data = [["Date", "Sales", "Forecast"]]

    for _, row in df.tail(10).iterrows():
        table_data.append([
            str(row["date"].date()),
            int(row["qty_sold"]),
            round(row["forecast"], 2)
        ])

    table = Table(table_data)
    table.setStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 1, colors.black)
    ])

    elements.append(table)

    doc.build(elements)

    buffer.seek(0)
    return buffer


# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")

item = st.sidebar.selectbox("Select Item", forecast_df["item_id"].unique())

date_range = st.sidebar.date_input(
    "Date Range",
    [forecast_df["date"].min(), forecast_df["date"].max()]
)

# ---------------- FILTER ----------------
df = forecast_df[
    (forecast_df["item_id"] == item) &
    (forecast_df["date"] >= pd.to_datetime(date_range[0])) &
    (forecast_df["date"] <= pd.to_datetime(date_range[1]))
]

inv = inventory_df[inventory_df["item_id"] == item]

# ---------------- HEADER ----------------
st.markdown('<p class="big-title">🛒 Retail Intelligence Dashboard</p>', unsafe_allow_html=True)
st.caption("Forecasting • Inventory Optimization • Insights")

# ---------------- KPIs ----------------
if not df.empty:
    avg_sales = round(df["qty_sold"].mean(), 2)
    avg_forecast = round(df["forecast"].mean(), 2)
    max_demand = int(df["forecast"].max())

    c1, c2, c3 = st.columns(3)

    c1.markdown(f'<div class="card">Avg Sales<br><h2>{avg_sales}</h2></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card">Forecast<br><h2>{avg_forecast}</h2></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card">Max Demand<br><h2>{max_demand}</h2></div>', unsafe_allow_html=True)

# ---------------- CHART ----------------
st.subheader("📈 Sales vs Forecast")
st.line_chart(df.set_index("date")[["qty_sold", "forecast"]])

# ---------------- INVENTORY ----------------
st.subheader("📦 Inventory")

if not inv.empty:
    latest = inv.iloc[-1]

    c1, c2, c3 = st.columns(3)

    c1.metric("Safety Stock", int(latest["safety_stock"]))
    c2.metric("Reorder Point", int(latest["reorder_point"]))
    c3.metric("Order Qty", int(latest["recommended_order"]))

    st.dataframe(inv)

# ---------------- DOWNLOAD ----------------
csv = df.to_csv(index=False).encode("utf-8")

st.download_button("Download Data", csv, "forecast.csv", "text/csv")




st.subheader("📄 Download Report")

pdf_file = generate_pdf(df, item)

st.download_button(
    label="Download PDF Report",
    data=pdf_file,
    file_name=f"report_item_{item}.pdf",
    mime="application/pdf"
)