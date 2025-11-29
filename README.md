# House Price Prediction System

A complete end to end House Price Prediction System capable of estimating property prices using machine learning techniques.The project involves data cleaning, exploratory data analysis (EDA), model training, and evaluation. Various regression algorithms were explored including Linear Regression, Decision Tree, and Random Forest with Random Forest giving the best predictive performance and an interactive Streamlit web application for real time predictions.

To accurately predict house prices based on important property features such as:

-Number of bedrooms

-Number of bathrooms

-Living area (sq. ft.)

-House condition

-Number of schools nearby

-Additional numerical and categorical housing attributes

**Dataset Description**

-Rows: 14,619

-Columns: 23

-Target Variable: Price

**Exploratory Data Analysis (EDA)
**
-Dataset loading and initial inspection

-Understanding dataset structure

-Displaying first rows, summary statistics, missing values

-Distribution plots of numerical features

-Price vs. Area Analysis

-Correlation heatmap

-Outlier detection and insights

-Visualizing relationships between price and other key attributes

**Machine Learning Models**

1)Linear Regression

-Used as a baseline model

-Evaluated using MAE, RMSE, R² score

2)Random Forest Regressor

-Performed better due to non-linear learning

-GridSearchCV used for hyperparameter tuning

-Tuned parameters improved accuracy and reduced error

-Final model selected for deployment

**Prediction Flow**

-User enters house details into Streamlit UI

-Data is preprocessed (scaled, encoded)

-Model performs inference

-The app returns:
  Predicted Price

 ** Technologies Used**

-Python

-Pandas

-NumPy

-Scikit-Learn

-Matplotlib 

-Seaborn

-Streamlit

-Jupyter Notebook

