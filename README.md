🎵 Song Popularity Prediction

A Machine Learning Project to Predict & Analyze Music Sucess 

📌 Project Overview

The Song Popularity Prediction project aims to build machine learning models capable of predicting the popularity of songs using audio features, artist attributes, and contextual factors. The project also includes functionalities like similar-song discovery, genre classification, clustering, and time-series trend forecasting.

This helps artists, record labels, streaming platforms, marketers, and advertisers make data-driven decisions about music production, marketing, playlist placements, and future trends.

📂 Dataset Description

The dataset contains audio-based and metadata features commonly extracted from Spotify API and other music sources.

Feature	Description
Song Duration	Length of track in milliseconds
Acousticness	Likelihood that the track is acoustic (0.0–1.0)
Year	Release year (2000–2023)
Danceability	Suitability for dancing based on rhythm & tempo
Energy	Intensity & activity measure
Instrumentalness	Probability that the track is instrumental
Key	Overall key of the track
Liveness	Probability of being recorded live
Loudness	Relative loudness in dB (−60 to 0)
Mode	Major (1) or Minor (0) scale
Speechiness	Amount of spoken words present
Tempo	Beats per minute (BPM)
Time Signature	Estimated time signature
Valence	Positiveness/happiness of the track
Song Popularity	Target variable (1 = popular, 0 = not popular)
🛠️ Methodology
1. Data Preprocessing

Handling missing values using imputation or deletion

Scaling numerical features using StandardScaler / MinMaxScaler

Encoding categorical features

Splitting into Training & Testing sets

Applying K-Fold Cross-Validation for better robustness

2. Model Building & Evaluation

Models used:

Linear Regression

Random Forest Regression

XGBoost Regression

Logistic Regression (for hit prediction)

SVM / Random Forest Classifier

Evaluation Metrics:

Mean Absolute Error (MAE)

Root Mean Squared Error (RMSE)

R-Squared Score

Accuracy / Precision / Recall (for classification)

🚀 Functionalities Implemented
✔️ 1. Time-Series Forecasting for Music Trends

ARIMA, Prophet, LSTM models

Predict genre popularity or future ranking trends

Helps producers & labels plan upcoming releases

✔️ 2. Audio Feature-Based Clustering

K-Means, DBSCAN, Hierarchical clustering

Groups songs by mood, energy, genre, etc.

Useful for playlist generation & recommendation engines

✔️ 3. Similar Song Prediction

Cosine similarity / Euclidean distance

KNN for nearest song matching

Uses features like tempo, energy, valence, key, etc.

✔️ 4. Song Popularity Prediction

Machine learning models (RF, XGBoost, Linear Regression)

Predicts song success based on audio and metadata

✔️ 5. Trend Analysis & Future Success Prediction

Forecasting upcoming genre or style preferences

Detecting influence of social trends (TikTok, collaborations)

✔️ 6. Hit Song Prediction

Binary classification (hit/not hit)

Uses Logistic Regression, Gradient Boosting

Defines hit threshold (popularity > 80)

✔️ 7. Genre Classification

Predicts genre based on audio features

Uses Random Forest, SVM, or deep learning

📊 Predictive Analytics Concepts Used
Regression Models
Linear Regression
Polynomial Regression
Random Forest Regression
XGBoost Regression
Classification Models
Logistic Regression
Support Vector Machine
Random Forest Classifier
Time-Series Forecasting
ARIMA
Facebook Prophet
LSTM (Long Short-Term Memory Networks)
Clustering Techniques
K-Means
Hierarchical Clustering
DBSCAN

📁 Project Structure
├── data/
│   └── songs.csv

├── notebooks/

│   ├── preprocessing.ipynb

│   ├── clustering.ipynb

│   ├── regression_models.ipynb

│   ├── classification_models.ipynb

│   └── time_series_forecasting.ipynb

│   ├── preprocess.py

│   ├── train_model.py

│   ├── evaluate.py

│   └── utils.py

├── README.md

└── requirements.txt

🧪 How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

2️⃣ Run Preprocessing
python src/preprocess.py

3️⃣ Train the Model
python src/train_model.py

4️⃣ Evaluate the Model
python src/evaluate.py

🛠️ Tools & Technologies

Python

Pandas, NumPy

Scikit-Learn

XGBoost

Matplotlib, Seaborn

Statsmodels (ARIMA)

📈 Results

Achieved high accuracy in predicting song popularity

Identified useful clusters for recommendation

Detected emerging music trends using forecasting

Successfully classified hit songs with ML models
