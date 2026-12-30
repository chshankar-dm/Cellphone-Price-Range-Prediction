# 📱 Mobile Phone Price Range Prediction

### Machine Learning Classification | Logistic Regression | Streamlit

A machine learning web application that predicts the price category of a mobile phone based on its technical specifications. The application uses Logistic Regression to classify mobile devices into four price ranges and provides an interactive interface built with Streamlit.

<p align="center">
  <a href="https://cellphone-price-range-prediction-wlwtucfpjvdoi9z6fvqser.streamlit.app/">
    <strong>🚀 Live Demo – Try the Application</strong>
  </a>
</p>

<p align="center">
  <a href="https://github.com/chshankar-dm/Cellphone-Price-Range-Prediction">
    <img src="https://img.shields.io/badge/GitHub-Repository-black?logo=github" alt="GitHub Repository"/>
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Machine%20Learning-Logistic%20Regression-orange" alt="Machine Learning"/>
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" alt="Streamlit"/>
</p>

---

## 📌 Project Overview

The objective of this project is to develop a machine learning classification model that predicts the price range of mobile phones using their hardware and technical specifications.

The model analyses 20 input features and classifies a mobile phone into one of four price categories.

### Key Highlights

- Dataset containing 2,000 mobile phone records.
- 20 technical input features.
- Four-class price range classification.
- Logistic Regression machine learning algorithm.
- Missing-value handling using median imputation.
- Feature scaling for model preprocessing.
- Interactive Streamlit web application.
- Prediction confidence visualization.
- Deployed using Streamlit Community Cloud.

## 🎯 Prediction Categories

The model predicts one of the following categories:

| Class | Price Category |
|---|---|
| 0 | Low |
| 1 | Medium |
| 2 | High |
| 3 | Very High |

**Note:** The model predicts a broad price category rather than an exact mobile phone selling price.

## 📊 Dataset Information

The project uses a mobile phone specification dataset with:

| Attribute | Description |
|---|---|
| Total Records | 2,000 |
| Input Features | 20 |
| Target Variable | `price_range` |
| Problem Type | Multi-class Classification |
| Output Classes | 4 |

The input features include mobile phone specifications such as:

- Battery power
- RAM
- Internal memory
- Mobile weight
- Screen dimensions
- Pixel resolution
- Processor clock speed
- Front and primary camera specifications
- Connectivity features
- Other hardware specifications

## 🤖 Machine Learning Approach

### Algorithm: Logistic Regression

Logistic Regression is used as the classification algorithm to predict the mobile phone price category.

### Model Development Workflow

1. Load the mobile phone dataset.
2. Explore and prepare the dataset.
3. Handle missing values using median imputation.
4. Apply feature scaling.
5. Train the Logistic Regression classifier.
6. Evaluate the classification model.
7. Save the trained model using Joblib.
8. Integrate the model into the Streamlit application.

### Model Evaluation

The original notebook reports approximately:

- Cross-validation accuracy: 96%
- Held-out test accuracy: 98.25%

These are notebook-reported evaluation results. Actual performance should be interpreted in the context of the corresponding evaluation procedure and dataset split.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and preprocessing |
| Logistic Regression | Classification algorithm |
| Joblib | Model serialization |
| Streamlit | Interactive web application |
| Matplotlib / Plotly | Data visualization, where used |
| Jupyter Notebook | Model development and experimentation |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
Cellphone_Price_Range/
│
├── Data/
│   └── Dataset files
│
├── app.py
│
├── train_model.py
│
├── mobile_price_model.joblib
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── PRCP-1009-Cellphone Price Range.ipynb
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/chshankar-dm/Cellphone-Price-Range-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Cellphone-Price-Range-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install the required libraries

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## ▶️ Running the Application

Start the Streamlit application using:

```bash
python -m streamlit run app.py
```

Open your browser and visit:

```text
http://localhost:8501
```

The mobile phone price prediction application will be available locally.

## 🌐 Live Application

The project is deployed using Streamlit Community Cloud.

**Try the application here:**

https://cellphone-price-range-prediction-wlwtucfpjvdoi9z6fvqser.streamlit.app/

## 🔗 Project Repository

**GitHub:** 

https://github.com/chshankar-dm/Cellphone-Price-Range-Prediction

## 🔮 Future Improvements

- Experiment with additional classification algorithms.
- Perform hyperparameter tuning.
- Improve model generalization and evaluation.
- Add more interactive visualizations.
- Expand the dataset with additional mobile phone specifications.
- Improve prediction explanations and model interpretability.

## 👨‍💻 Author

**Shankar**

GitHub: [@chshankar-dm](https://github.com/chshankar-dm)

---

<p align="center">
  <strong>Developed as a Machine Learning Project</strong>
  <br/>
  Python | Scikit-learn | Logistic Regression | Streamlit
</p>