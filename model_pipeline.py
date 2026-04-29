import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle

def main():
    print("Loading data...")
    # 1. Load Data
    try:
        df = pd.read_csv("scraped_books.csv")
    except FileNotFoundError:
        print("scraped_books.csv not found! Please run scraper.py first.")
        return

    print("Cleaning data...")
    # 2. Data Cleaning
    # Drop rows where Price or Rating might be null (though our scraper handles missing gracefully)
    df = df.dropna(subset=['Price', 'Rating', 'Category'])

    # Basic feature engineering (if any)
    # The dataset already has Rating as float, Availability as int, Price as float.
    
    # Save the cleaned dataset for the Dashboard
    df.to_csv("cleaned_books.csv", index=False)
    print("Cleaned data saved to cleaned_books.csv")

    print("Building model...")
    # 3. Features and Target
    X = df[['Category', 'Rating', 'Availability']]
    y = df['Price']

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Create a Pipeline
    # OneHotEncode the 'Category' column, pass through 'Rating' and 'Availability'
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore'), ['Category'])
        ],
        remainder='passthrough'
    )

    # Define the model
    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
    ])

    # 5. Train the model
    model.fit(X_train, y_train)

    print("Evaluating model...")
    # 6. Evaluation
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)

    print(f"Model Performance:")
    print(f"MAE:  {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R²:   {r2:.4f}")

    print("Exporting model...")
    # 7. Export the trained Pipeline
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    
    print("Model saved to model.pkl successfully!")

if __name__ == "__main__":
    main()
