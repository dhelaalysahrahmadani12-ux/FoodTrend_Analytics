import streamlit as st
import plotly.graph_objects as go
import csv

from pathlib import Path

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FoodTrend Analytics",
    page_icon="🍃",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
ANALYTICS = DATA / "analytics"
BENCHMARK = DATA / "benchmark"

# ==========================================
# DATA LOADER - WITHOUT PANDAS
# ==========================================

@st.cache_data
def load_data(folder):

    files = sorted(Path(folder).glob("part-*.csv"))

    if not files:
        st.error(f"Data tidak ditemukan: {folder}")
        st.stop()

    rows = []

    for file in files:
        with open(file, encoding="utf-8") as f:
            rows.extend(csv.DictReader(f))

    return rows


def values(data, key):
    return [float(r[key]) for r in data]


def number(value):
    return f"{float(value):,.0f}"


def chart_layout(fig, title, xlabel, ylabel):

    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font=dict(color="#E2E8F0"),
        xaxis_title=xlabel,
        yaxis_title=ylabel,
        margin=dict(l=30, r=30, t=65, b=40),
        height=430
    )

    return fig


def bar_chart(data, x, y, title, color="#10B981"):

    fig = go.Figure(
        go.Bar(
            x=[r[x] for r in data],
            y=values(data, y),
            marker_color=color
        )
    )

    return chart_layout(fig, title, x, y)


def line_chart(data, x, y, title):

    fig = go.Figure(
        go.Scatter(
            x=[r[x] for r in data],
            y=values(data, y),
            mode="lines+markers",
            line=dict(color="#34D399", width=3),
            fill="tozeroy"
        )
    )

    return chart_layout(fig, title, x, y)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #334155;
}

[data-testid="stMetricValue"] {
    color: #34D399;
}

h1, h2, h3 {
    color: #F8FAFC;
}

.main-title {
    color: #34D399;
    font-size: 36px;
    font-weight: 800;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🍃 FoodTrend")

    st.caption("Big Data Intelligence Platform")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Food Categories",
            "Sales Trends",
            "City & Promotion",
            "Performance Benchmarking",
            "Resource Monitoring"
        ]
    )

    st.divider()

    st.success("Analytics data ready")

    st.caption("Powered by Apache Spark")

    st.caption("FoodTrend Analytics v1.0")

# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">FoodTrend Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Scalable Big Data Pipeline & Food Sales Intelligence</div>',
    unsafe_allow_html=True
)

# ==========================================
# PAGE 1 - OVERVIEW
# ==========================================

if page == "Overview":

    st.header("Analytics Overview")

    kpi = load_data(ANALYTICS / "kpi")[0]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Raw Dataset", "5.17 GB")

    c2.metric(
        "Food Sales Records",
        number(kpi["total_records"])
    )

    c3.metric(
        "Total Products",
        number(kpi["total_products"])
    )

    c4.metric(
        "Total Stores",
        number(kpi["total_stores"])
    )

    c5, c6, c7, c8 = st.columns(4)

    c5.metric(
        "Net Sales Quantity",
        number(kpi["net_unit_sales"])
    )

    c6.metric(
        "Food Categories",
        number(kpi["total_categories"])
    )

    c7.metric(
        "Total Cities",
        number(kpi["total_cities"])
    )

    c8.metric("Processing Engine", "PySpark")

    st.caption(
        f"Data period: {kpi['start_date']} "
        f"to {kpi['end_date']}"
    )

    st.divider()

    monthly = load_data(
        ANALYTICS / "monthly_sales"
    )

    monthly = sorted(
        monthly,
        key=lambda r: r["year_month"]
    )

    st.plotly_chart(
        line_chart(
            monthly,
            "year_month",
            "total_sales",
            "Monthly Food Sales Trend"
        ),
        use_container_width=True
    )

    categories = load_data(
        ANALYTICS / "category_sales"
    )

    categories = sorted(
        categories,
        key=lambda r: float(r["total_sales"]),
        reverse=True
    )[:10]

    st.plotly_chart(
        bar_chart(
            categories,
            "family",
            "total_sales",
            "Top 10 Food Categories"
        ),
        use_container_width=True
    )

# ==========================================
# PAGE 2 - FOOD CATEGORIES
# ==========================================

elif page == "Food Categories":

    st.header("Food Category Analytics")

    data = load_data(
        ANALYTICS / "category_sales"
    )

    available = sorted(
        [r["family"] for r in data]
    )

    selected = st.multiselect(
        "Select Food Categories",
        available,
        default=available
    )

    filtered = [
        r for r in data
        if r["family"] in selected
    ]

    filtered = sorted(
        filtered,
        key=lambda r: float(r["total_sales"]),
        reverse=True
    )

    if filtered:

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Selected Categories",
            len(filtered)
        )

        c2.metric(
            "Top Category",
            filtered[0]["family"]
        )

        c3.metric(
            "Positive Sales Quantity",
            number(sum(values(filtered, "total_sales")))
        )

        st.plotly_chart(
            bar_chart(
                filtered,
                "family",
                "total_sales",
                "Food Category Performance"
            ),
            use_container_width=True
        )

        fig = go.Figure(
            go.Pie(
                labels=[r["family"] for r in filtered],
                values=values(filtered, "total_sales"),
                hole=0.55
            )
        )

        fig = chart_layout(
            fig,
            "Food Category Sales Distribution",
            "",
            ""
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Category Data")
        st.table(filtered)

    else:
        st.info("Select at least one category.")

    st.caption(
        "Consumer preference is represented by "
        "aggregate product sales, not individual customers."
    )

# ==========================================
# PAGE 3 - SALES TRENDS
# ==========================================

elif page == "Sales Trends":

    st.header("Sales Trend Analysis")

    monthly = load_data(
        ANALYTICS / "monthly_sales"
    )

    yearly = load_data(
        ANALYTICS / "yearly_sales"
    )

    years = sorted({
        r["year_month"][:4]
        for r in monthly
    })

    selected_year = st.selectbox(
        "Select Year",
        ["All Years"] + years
    )

    if selected_year != "All Years":

        monthly = [
            r for r in monthly
            if r["year_month"].startswith(selected_year)
        ]

    monthly = sorted(
        monthly,
        key=lambda r: r["year_month"]
    )

    st.metric(
        "Selected Period Net Sales",
        number(sum(values(monthly, "total_sales")))
    )

    st.plotly_chart(
        line_chart(
            monthly,
            "year_month",
            "total_sales",
            "Monthly Sales Trend"
        ),
        use_container_width=True
    )

    yearly = sorted(
        yearly,
        key=lambda r: r["year"]
    )

    st.plotly_chart(
        bar_chart(
            yearly,
            "year",
            "total_sales",
            "Yearly Sales Comparison",
            "#3B82F6"
        ),
        use_container_width=True
    )

    st.info(
        "The 2017 dataset does not cover "
        "a complete calendar year."
    )

    st.subheader("Monthly Sales Data")
    st.table(monthly)

# ==========================================
# PAGE 4 - CITY AND PROMOTION
# ==========================================

elif page == "City & Promotion":

    st.header("City & Promotion Analysis")

    city = load_data(
        ANALYTICS / "city_sales"
    )

    promotion = load_data(
        ANALYTICS / "promotion_sales"
    )

    city = sorted(
        city,
        key=lambda r: float(r["total_sales"]),
        reverse=True
    )

    limit = st.slider(
        "Number of Cities",
        min_value=1,
        max_value=len(city),
        value=min(10, len(city))
    )

    st.plotly_chart(
        bar_chart(
            city[:limit],
            "city",
            "total_sales",
            "Top Cities by Sales",
            "#3B82F6"
        ),
        use_container_width=True
    )

    st.divider()

    st.subheader("Promotion Performance")

    columns = st.columns(len(promotion))

    for col, row in zip(columns, promotion):

        col.metric(
            row["promotion_status"],
            f"{float(row['average_sales']):.2f}",
            help="Average sales quantity per record"
        )

    st.plotly_chart(
        bar_chart(
            promotion,
            "promotion_status",
            "average_sales",
            "Average Sales by Promotion Status"
        ),
        use_container_width=True
    )

    st.table(promotion)

    st.caption(
        "This comparison is descriptive and does "
        "not establish a causal effect of promotion."
    )

# ==========================================
# PAGE 5 - PERFORMANCE BENCHMARKING
# ==========================================

elif page == "Performance Benchmarking":

    st.header("Big Data Performance Benchmark")

    benchmark = load_data(
        BENCHMARK / "benchmark_results"
    )

    operations = [
        "Count",
        "Filter",
        "GroupBy"
    ]

    formats = [
        "CSV",
        "Parquet",
        "Partitioned Parquet"
    ]

    colors = [
        "#EF4444",
        "#3B82F6",
        "#10B981"
    ]

    fig = go.Figure()

    for fmt, color in zip(formats, colors):

        times = []

        for operation in operations:

            row = next(
                r for r in benchmark
                if r["format"] == fmt
                and r["operation"] == operation
            )

            times.append(
                float(row["execution_time"])
            )

        fig.add_trace(
            go.Bar(
                name=fmt,
                x=operations,
                y=times,
                marker_color=color,
                text=[f"{t:.2f}s" for t in times],
                textposition="auto"
            )
        )

    fig.update_layout(barmode="group")

    fig = chart_layout(
        fig,
        "CSV vs Parquet vs Partitioned Parquet",
        "Operation",
        "Execution Time (Seconds)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Execution Time & Speedup")

    for operation in operations:

        subset = [
            r for r in benchmark
            if r["operation"] == operation
        ]

        fastest = min(
            subset,
            key=lambda r: float(r["execution_time"])
        )

        csv_time = next(
            float(r["execution_time"])
            for r in subset
            if r["format"] == "CSV"
        )

        best_time = float(fastest["execution_time"])

        speedup = csv_time / best_time

        st.success(
            f"{operation}: {fastest['format']} "
            f"— {speedup:.2f}x relative to CSV"
        )

    st.table(benchmark)

    st.divider()

    st.subheader("Pandas vs PySpark")

    engine = load_data(
        BENCHMARK / "engine_benchmark"
    )

    engine = sorted(
        engine,
        key=lambda r: int(r["dataset_size"])
    )

    fig2 = go.Figure()

    fig2.add_trace(
        go.Scatter(
            x=values(engine, "dataset_size"),
            y=values(engine, "pandas_time"),
            name="Pandas",
            mode="lines+markers",
            line=dict(color="#3B82F6", width=3)
        )
    )

    fig2.add_trace(
        go.Scatter(
            x=values(engine, "dataset_size"),
            y=values(engine, "pyspark_time"),
            name="PySpark",
            mode="lines+markers",
            line=dict(color="#10B981", width=3)
        )
    )

    fig2 = chart_layout(
        fig2,
        "Processing Engine Scalability",
        "Dataset Size (Rows)",
        "Execution Time (Seconds)"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.table(engine)

# ==========================================
# PAGE 6 - RESOURCE MONITORING
# ==========================================

elif page == "Resource Monitoring":

    st.header("System Resource Monitoring")

    resource = load_data(
        BENCHMARK / "resource_monitoring"
    )

    resource = sorted(
        resource,
        key=lambda r: float(r["elapsed_time"])
    )

    ram = values(resource, "ram_used_gb")
    cpu = values(resource, "cpu_percent")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Peak RAM",
        f"{max(ram):.2f} GB"
    )

    c2.metric(
        "Average RAM",
        f"{sum(ram)/len(ram):.2f} GB"
    )

    c3.metric(
        "Peak CPU",
        f"{max(cpu):.2f}%"
    )

    c4.metric(
        "Average CPU",
        f"{sum(cpu)/len(cpu):.2f}%"
    )

    st.plotly_chart(
        line_chart(
            resource,
            "elapsed_time",
            "ram_used_gb",
            "RAM Usage During PySpark Processing"
        ),
        use_container_width=True
    )

    st.plotly_chart(
        line_chart(
            resource,
            "elapsed_time",
            "cpu_percent",
            "CPU Usage During PySpark Processing"
        ),
        use_container_width=True
    )

    st.caption(
        "Recorded Colab system resource usage "
        "during the previous benchmark."
    )

    st.divider()

    st.subheader("In-Memory Computing")

    memory = load_data(
        BENCHMARK / "in_memory"
    )[0]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Non-Cache",
        f"{float(memory['non_cache_time']):.2f}s"
    )

    c2.metric(
        "Cache",
        f"{float(memory['cache_time']):.2f}s"
    )

    c3.metric(
        "Speedup",
        f"{float(memory['speedup']):.2f}x"
    )

    fig = go.Figure(
        go.Bar(
            x=["Non-Cache", "Cache"],
            y=[
                float(memory["non_cache_time"]),
                float(memory["cache_time"])
            ],
            marker_color=[
                "#3B82F6",
                "#10B981"
            ]
        )
    )

    fig = chart_layout(
        fig,
        "Cache vs Non-Cache Benchmark",
        "Method",
        "Execution Time (Seconds)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.metric(
        "Cache Preparation Time",
        f"{float(memory['cache_load_time']):.2f}s"
    )

    if float(memory["speedup"]) < 1:

        st.warning(
            "Cache was slower than non-cache "
            "in the recorded experiment."
        )

    else:

        st.success(
            "Cache improved repeated processing performance."
        )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "FoodTrend Analytics | Big Data & Distributed Computing "
    "| Apache Spark | Streamlit"
)
