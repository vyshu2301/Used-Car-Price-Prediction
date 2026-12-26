# 🚗 Used Car Price Prediction

### Machine Learning | Predictive Analytics | Python

\<p align="center">   \*\*A Machine Learning Project by Ramana Vyshnavi\*\* \</p>

## 📌 Project Overview

Used Car Price Prediction is a Machine Learning project that estimates the selling price of pre-owned vehicles based on their features.

The project uses historical vehicle data and compares two regression algorithms to identify a suitable prediction model.

## 🎯 Project Objectives

- Analyze used car market data.
- Clean and preprocess the dataset.
- Perform Exploratory Data Analysis (EDA).
- Build Machine Learning prediction models.
- Evaluate and compare model performance.
- Identify important factors influencing car prices.

## 🛠️ Technologies & Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Google Colab
- GitHub

## 📂 Dataset Information

- Total records after cleaning: 299
- Total columns: 9
- Target variable: `Selling_Price`

**Important Features:**

- Year
- Present Price
- Kilometers Driven
- Fuel Type
- Seller Type
- Transmission
- Previous Owners

## ⚙️ Project Workflow

1. Dataset Collection
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis
4. Feature Encoding
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Feature Importance Analysis
9. Model Saving

## 🤖 Machine Learning Algorithms

**1. Linear Regression**

Used as a baseline regression model to predict used car selling prices.

**2. Decision Tree Regressor**

Used to learn relationships between vehicle features and selling prices.

## 📊 Model Performance

| Evaluation Metric | Linear Regression | Decision Tree |
| ----------------- | ----------------: | ------------: |
| MAE               |             1.473 |         1.062 |
| MSE               |             6.371 |         4.134 |
| RMSE              |             2.524 |         2.033 |
| R² Score          |             0.753 |         0.840 |

**Result:** Decision Tree performed better on the test dataset across all four evaluation metrics.

## 🔍 Key Findings

- Present Price was the most influential feature in the Decision Tree model.
- Vehicle manufacturing year also contributed to price prediction.
- The Decision Tree achieved an R² score of approximately 0.84 on the test set.

## 💾 Model Files

The trained models are saved using Joblib:

- `linear_regression_model.pkl`
- `decision_tree_model.pkl`

## 📈 Visualizations

The project includes visual analysis of:

- Fuel Type Distribution
- Transmission Distribution
- Selling Price Distribution
- Car Age vs Selling Price
- Feature Importance

## 🚀 Future Improvements

- Develop an interactive web application.
- Experiment with additional regression algorithms.
- Improve model generalization through hyperparameter tuning.
- Deploy the trained model.

## 🎓 Internship Details

**Organization:** SAM AI Technologies
**Domain:** Machine Learning
**Project:** Used Car Price Prediction
**Academic Year:** 2026–2027

## 👩‍💻 Author

**Ramana Vyshnavi**
B.Tech – Computer Science and Engineering (AI & ML)
Kallam Haranadhareddy Institute of Technology (KHIT)

---

⭐ If you find this project interesting, feel free to explore the repository!
