import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium

m = folium.Map(
    location=[17.3850, 78.4867],
    zoom_start=12
)

st_folium(m, width=1200)

# =====================================================
# PAGE CONFIG (MUST BE FIRST)
# =====================================================

st.set_page_config(
    page_title="Intelligent Route Planner",
    page_icon="🗺️",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #030712;
}

.hero {
    background: linear-gradient(
        135deg,
        #0EA5E9,
        #2563EB,
        #7C3AED
    );
    padding: 40px;
    border-radius: 25px;
    text-align: center;
    color: white;
    margin-bottom: 20px;
}

.route-card {
    background: #111827;
    padding: 20px;
    border-radius: 20px;
    border-left: 5px solid #00E5FF;
}

.timeline {
    background: #111827;
    padding: 12px;
    border-radius: 12px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">
<h1>🗺️ Intelligent Route Planner</h1>
<h3>Dijkstra Algorithm • FastAPI • Streamlit</h3>
<p>Professional Graph Based Navigation System</p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.header("⚙️ Route Controls")

    source = st.selectbox(
        "Source",
        ["A", "B", "C", "D", "E", "F"]
    )

    destination = st.selectbox(
        "Destination",
        ["A", "B", "C", "D", "E", "F"],
        index=5
    )

    run_btn = st.button(
        "🚀 Find Best Route",
        use_container_width=True
    )

# =====================================================
# KPI CARDS
# =====================================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("📍 Nodes", 6)

with c2:
    st.metric("🛣️ Roads", 8)

with c3:
    st.metric("⚡ Algorithm", "Dijkstra")

with c4:
    st.metric("🚀 Status", "Online")

st.divider()

# =====================================================
# ROUTE SEARCH
# =====================================================

if run_btn:

    try:

        response = requests.get(
            f"http://127.0.0.1:8000/route?source={source}&destination={destination}"
        )

        if response.status_code == 200:

            data = response.json()

            path = data["path"]
            distance = data["distance"]

            stops = len(path)

            st.success("✅ Route Found Successfully")

            # =====================================
            # METRICS
            # =====================================

            m1, m2, m3 = st.columns(3)

            with m1:
                st.metric(
                    "📏 Distance",
                    distance
                )

            with m2:
                st.metric(
                    "🛑 Stops",
                    stops
                )

            with m3:
                st.metric(
                    "⚡ Complexity",
                    "O(E log V)"
                )

            st.divider()

            # =====================================
            # ROUTE SUMMARY
            # =====================================

            st.subheader("🛣️ Route Summary")

            st.markdown(
                f"""
                <div class="route-card">
                <h2>{source} ➜ {destination}</h2>

                <p><b>Shortest Distance:</b> {distance}</p>

                <p><b>Total Stops:</b> {stops}</p>

                <p><b>Algorithm:</b> Dijkstra</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.divider()

            # =====================================
            # ROUTE JOURNEY
            # =====================================

            st.subheader("📍 Route Journey")

            for i, node in enumerate(path):

                st.markdown(
                    f"""
                    <div class="timeline">
                    Stop {i+1} ➜ <b>{node}</b>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.divider()

            # =====================================
            # TABLE
            # =====================================

            st.subheader("📋 Route Table")

            df = pd.DataFrame({
                "Stop": range(1, len(path)+1),
                "Location": path
            })

            st.dataframe(
                df,
                use_container_width=True
            )

            st.divider()

            # =====================================
            # ANALYTICS
            # =====================================

            chart_df = pd.DataFrame({
                "Metric": ["Distance", "Stops"],
                "Value": [distance, stops]
            })

            st.subheader("📈 Route Analytics")

            fig = px.bar(
                chart_df,
                x="Metric",
                y="Value",
                title="Route Performance"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("📊 Distribution")

            pie = px.pie(
                chart_df,
                names="Metric",
                values="Value",
                hole=0.6
            )

            st.plotly_chart(
                pie,
                use_container_width=True
            )

            st.divider()

            # =====================================
            # DOWNLOAD REPORT
            # =====================================

            report = f"""
INTELLIGENT ROUTE PLANNER REPORT

Source      : {source}
Destination : {destination}

Path:
{' -> '.join(path)}

Distance:
{distance}

Stops:
{stops}

Algorithm:
Dijkstra
"""

            st.download_button(
                "📄 Download Route Report",
                report,
                file_name="route_report.txt"
            )

            st.divider()

            st.subheader("🧠 DSA Concepts Used")

            st.info("""
• Graphs

• Adjacency List

• BFS

• DFS

• Dijkstra Algorithm

• Priority Queue (Min Heap)

• FastAPI Backend

• Streamlit Dashboard
            """)

        else:

            st.error(
                f"API Error: {response.status_code}"
            )

    except Exception as e:

        st.error(
            f"Connection Failed: {e}"
        )

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
---
### 🚀 Intelligent Route Planner Using Graph Algorithms

Python • FastAPI • Streamlit • NetworkX • Dijkstra

Built for DSA, Backend Development & Route Optimization
""")