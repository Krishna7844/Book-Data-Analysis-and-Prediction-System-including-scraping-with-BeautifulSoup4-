import streamlit as st
import pandas as pd
import plotly.express as px
import pickle

st.set_page_config(page_title="Book Analytics Dashboard", page_icon="📚", layout="wide")

# Custom CSS for a beautiful look
st.markdown("""
<style>
    .metric-card {
        background-color: #1E1E1E;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
    }
    .metric-value {
        font-size: 36px;
        font-weight: bold;
        color: #00A3E0;
    }
    .metric-label {
        font-size: 16px;
        color: #B0B0B0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_books.csv")

@st.cache_resource
def load_model():
    with open("model.pkl", "rb") as f:
        return pickle.load(f)

# Load data and model
try:
    df = load_data()
    model = load_model()
    data_loaded = True
except FileNotFoundError:
    st.error("Data or model file missing! Please run scraper.py and model_pipeline.py first.")
    data_loaded = False

if data_loaded:
    st.title("📚 Book Analytics Capstone Project")
    st.markdown("An end-to-end Machine Learning project analyzing books from *books.toscrape.com*")

    # --- SIDEBAR FILTERS ---
    st.sidebar.header("Global Filters")
    all_categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
    selected_category = st.sidebar.selectbox("Select Category", all_categories)
    
    if selected_category != "All":
        filtered_df = df[df["Category"] == selected_category]
    else:
        filtered_df = df.copy()

    # Create Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📈 Exploratory Analysis", "🤖 ML Predictor", "📄 Data Viewer"])

    # --- TAB 1: OVERVIEW ---
    with tab1:
        st.subheader("Key Performance Indicators")
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Total Books</div><div class="metric-value">{len(filtered_df)}</div></div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Average Price</div><div class="metric-value">£{filtered_df["Price"].mean():.2f}</div></div>', unsafe_allow_html=True)
        with col3:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Average Rating</div><div class="metric-value">{filtered_df["Rating"].mean():.2f} ⭐</div></div>', unsafe_allow_html=True)
        with col4:
            st.markdown(f'<div class="metric-card"><div class="metric-label">Total Stock Available</div><div class="metric-value">{filtered_df["Availability"].sum()}</div></div>', unsafe_allow_html=True)

        st.subheader("Category Distribution")
        cat_counts = filtered_df["Category"].value_counts().reset_index()
        cat_counts.columns = ["Category", "Count"]
        fig1 = px.bar(cat_counts.head(15), x="Category", y="Count", title="Top 15 Categories by Volume", color="Count", color_continuous_scale="Blues")
        st.plotly_chart(fig1, use_container_width=True)

    # --- TAB 2: EXPLORATORY ANALYSIS ---
    with tab2:
        st.subheader("Data Visualizations")
        col1, col2 = st.columns(2)
        
        with col1:
            fig2 = px.scatter(filtered_df, x="Rating", y="Price", color="Category", 
                              title="Rating vs Price", opacity=0.7, hover_data=["Title"])
            st.plotly_chart(fig2, use_container_width=True)
            
        with col2:
            fig3 = px.histogram(filtered_df, x="Price", nbins=20, title="Price Distribution", color_discrete_sequence=["#00A3E0"])
            st.plotly_chart(fig3, use_container_width=True)
            
        st.subheader("Average Price by Rating")
        avg_price_rating = filtered_df.groupby("Rating")["Price"].mean().reset_index()
        fig4 = px.line(avg_price_rating, x="Rating", y="Price", markers=True, title="Average Price vs Star Rating")
        st.plotly_chart(fig4, use_container_width=True)

    # --- TAB 3: ML PREDICTOR ---
    with tab3:
        st.subheader("🤖 Predict Book Price")
        st.markdown("Use the trained **Random Forest Regressor** to predict the price of a book based on its features.")
        
        with st.form("prediction_form"):
            col1, col2, col3 = st.columns(3)
            with col1:
                input_cat = st.selectbox("Category", sorted(df["Category"].unique()))
            with col2:
                input_rating = st.slider("Star Rating", min_value=1, max_value=5, value=3)
            with col3:
                input_avail = st.number_input("In-Stock Availability", min_value=0, max_value=200, value=10)
                
            submit_button = st.form_submit_button(label="Predict Price")
            
        if submit_button:
            input_df = pd.DataFrame({
                "Category": [input_cat],
                "Rating": [input_rating],
                "Availability": [input_avail]
            })
            prediction = model.predict(input_df)[0]
            st.success(f"Predicted Price: **£{prediction:.2f}**")
            
            st.info("Note: The model evaluates non-linear relationships between Category, Availability, and Rating to determine the likely price point on books.toscrape.com.")

    # --- TAB 4: DATA VIEWER ---
    with tab4:
        st.subheader("Raw Data")
        st.dataframe(filtered_df, use_container_width=True)