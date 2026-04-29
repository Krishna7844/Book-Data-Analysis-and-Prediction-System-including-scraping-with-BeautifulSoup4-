# End-to-End Book Analytics Capstone Project 📚

Welcome to my Capstone Data Science Project! This project demonstrates a complete end-to-end machine learning and data analytics workflow, from data acquisition via web scraping to deploying an interactive dashboard.

## 🎯 Project Objective
The objective of this project is to collect, clean, analyze, model, and visualize real-world data to derive meaningful insights and communicate them through an interactive Streamlit dashboard.

The dataset used in this project is scraped directly from [books.toscrape.com](http://books.toscrape.com/), a sandbox website for web scraping.

## 🛠️ Tech Stack
- **Web Scraping:** `requests`, `BeautifulSoup4`, `concurrent.futures` (multi-threading)
- **Data Cleaning & EDA:** `pandas`, `numpy`
- **Machine Learning:** `scikit-learn` (Random Forest Regressor, Pipeline, ColumnTransformer)
- **Visualization:** `plotly`
- **Dashboard Deployment:** `streamlit`

## 📂 Repository Structure
- `scraper.py`: High-performance multi-threaded scraper.
- `model_pipeline.py`: Python script for data cleaning, preprocessing, and training the Random Forest Regressor.
- `app.py`: The interactive Streamlit dashboard application.
- `scraped_books.csv` & `cleaned_books.csv`: Raw and processed datasets.
- `model.pkl`: The exported machine learning pipeline.

## 🚀 Workflow Details

### 1. Web Scraping (`scraper.py`)
- Built an asynchronous, multi-threaded python scraper to efficiently extract all 1000 books from the catalogue.
- Extracts detailed fields: `Title`, `Category`, `Price`, `Star Rating`, `In-Stock Availability`, `UPC`, and `Description`.
- The raw data is saved to `scraped_books.csv`.

### 2. Data Cleaning & ML Pipeline (`model_pipeline.py`)
- Reads the scraped data and performs data cleaning (handling nulls, data type conversions).
- Saves a processed version to `cleaned_books.csv` for the dashboard.
- Trains a **Random Forest Regressor** to predict the `Price` of a book based on its `Category`, `Rating`, and `Availability`.
- Uses a `ColumnTransformer` with `OneHotEncoder` for categorical variables.
- Exports the trained model and preprocessing pipeline as `model.pkl`.
*(Note: Since books.toscrape.com uses randomly assigned dummy prices, the model's predictive accuracy is naturally low, but the architecture serves as a perfect demonstration of an ML pipeline).*

### 3. Interactive Dashboard (`app.py`)
- A visually stunning, interactive web application built with Streamlit.
- Features **four main sections** (Tabs):
  1. **📊 Overview:** High-level KPIs and Category distributions.
  2. **📈 Exploratory Analysis:** Interactive Plotly charts (Scatter plots, histograms) to analyze pricing and rating trends.
  3. **🤖 ML Predictor:** A user-friendly form where users can input features (Category, Rating, Stock) and get real-time price predictions using the pickled Random Forest model.
  4. **📄 Data Viewer:** A raw data inspection table.

## 🏃‍♂️ How to Run the Project Locally

### Prerequisites
Make sure you have Python installed. Install the required dependencies:
```bash
pip install beautifulsoup4 requests pandas scikit-learn plotly streamlit
```

### Step-by-Step Execution
1. **Scrape the Data:**
   Run the scraper to generate the raw dataset.
   ```bash
   python scraper.py
   ```
2. **Train the Model:**
   Process the data and export the ML model.
   ```bash
   python model_pipeline.py
   ```
3. **Launch the Dashboard:**
   Start the interactive Streamlit app.
   ```bash
   streamlit run app.py
   ```

## 📈 Key Insights
- Demonstrated the ability to handle a real-world, unstructured data science workflow.
- Transformed scraped web data into structured, actionable intelligence.
- Deployed a highly professional interactive reporting solution.
