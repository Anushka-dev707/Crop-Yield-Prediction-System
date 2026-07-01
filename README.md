# 🌾 AgriYield AI: Machine Learning Based Crop Yield Prediction Using Soil and Climatic Parameters

## Abstract

Agricultural productivity plays a critical role in ensuring food security and sustainable economic growth. Accurate prediction of crop yield enables farmers and policymakers to make informed decisions regarding resource allocation, irrigation planning, and fertilizer management.

This project presents **AgriYield AI**, a machine learning framework for crop yield prediction using multi-source agricultural datasets containing soil characteristics, climatic conditions, and cultivation parameters. The system integrates environmental features such as temperature, rainfall, humidity, and soil nutrients (Nitrogen, Phosphorus, Potassium) to estimate crop productivity and generate agronomic recommendations.

An interactive Streamlit-based application was developed to demonstrate real-time prediction capabilities and provide actionable insights for precision agriculture.

---

## Research Motivation

Traditional crop yield estimation techniques often rely on historical averages and manual observations, making them less effective under changing environmental conditions.

The objectives of this study are:

- To develop a machine learning model capable of predicting crop yield with high accuracy.
- To analyze the impact of soil nutrients and weather conditions on agricultural productivity.
- To provide interpretable recommendations for improving crop yield.
- To support data-driven decision making in precision agriculture.

---

## Dataset Description

The study utilizes multiple agricultural datasets containing information from different Indian states.

### Dataset Components

- Crop Information
- State Information
- Seasonal Information
- Cultivated Area
- Fertilizer Usage
- Pesticide Usage
- Average Temperature
- Total Rainfall
- Average Humidity
- Soil Nitrogen Content
- Soil Phosphorus Content
- Soil Potassium Content
- Soil pH
- Crop Production Statistics

---

## Methodology

The proposed framework follows the following pipeline:

### 1. Data Collection
Agricultural datasets were collected from publicly available sources and government repositories.

### 2. Data Preprocessing
- Missing value treatment
- Data cleaning
- Feature selection
- Label encoding of categorical variables
- Feature engineering

### 3. Model Training
Multiple machine learning algorithms were trained and evaluated:

- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor
- Extra Trees Regressor
- CatBoost Regressor
- LightGBM Regressor

### 4. Hyperparameter Optimization
Hyperparameter tuning was performed to improve model generalization performance.

### 5. Evaluation
Models were evaluated using:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

---

## Experimental Results

| Model | Test R² Score |
|-------|--------------|
| Random Forest | **0.953980** |
| XGBoost | 0.929314 |
| Decision Tree | 0.925371 |
| CatBoost | 0.851992 |
| LightGBM | 0.811859 |
| Extra Trees | 0.802986 |

### Best Model Performance

**Random Forest Regressor**

- Test R² Score: **0.953980**
- Test MAE: **12.89**
- Test RMSE: **196.76**

The Random Forest model demonstrated superior generalization performance and was selected as the final prediction model.

---

## System Architecture

```text
Input Features
      ↓
Data Preprocessing
      ↓
Feature Encoding
      ↓
Machine Learning Model
      ↓
Yield Prediction
      ↓
Recommendation Engine
```

---

## Recommendation System

In addition to yield prediction, the framework provides recommendations based on:

- Soil Nutrient Levels
- Soil pH Conditions
- Rainfall Availability
- Temperature Conditions
- Predicted Yield Category

The recommendation engine supports informed agricultural interventions and resource optimization.

---

## Application Features

- Interactive Streamlit Dashboard
- Real-time Crop Yield Prediction
- Soil Health Analysis
- Weather-Based Insights
- Fertilizer Recommendations
- Irrigation Recommendations

---

## Project Structure

```text
AgriYield-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── crop_encoder.pkl
├── season_encoder.pkl
├── state_encoder.pkl
├── crop_yield_prediction_ML_project.ipynb
│
├── screenshots/
│   ├── home_page.png
│   ├── prediction_result.png
│   ├── recommendations.png
│
└── research_paper/
```

## 📷 Application Screenshots

### Home Interface

![Home Interface](screenshots/home_page.png)

---

### Prediction Module

![Prediction Module](screenshots/prediction_result.png)

---

### Recommendation Engine

![Recommendation Engine](screenshots/recommendations.png)

---



## Research Contribution

This work contributes towards the application of machine learning techniques for precision agriculture and demonstrates the potential of data-driven approaches in improving crop management strategies.

---

## Author

**Anushka Goyal**

B.Tech Artificial Intelligence and Data Science  
Indira Gandhi Delhi Technical University for Women (IGDTUW)

**Anshika Kumari**

B.Tech Artificial Intelligence and Data Science  
Indira Gandhi Delhi Technical University for Women (IGDTUW)


