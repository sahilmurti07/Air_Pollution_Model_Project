<div align="center">

# 🌬️ Air Quality Index (AQI) Predictor 🌫️

**A web application built with Python and Streamlit to predict air quality based on pollutant data using a machine learning model.**

</div>

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.27%2B-red?style=for-the-badge&logo=streamlit)](https://streamlit.io)
[![Scikit-learn](https://img.shields.io/badge/SciKit--Learn-1.3%2B-orange?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

</div>

---

> This project leverages the power of machine learning to forecast the Air Quality Index, providing a clear and accessible tool for understanding atmospheric pollution. The interactive interface allows users to input various pollutant levels and receive an instant AQI prediction.

<br>

<div align="center">

# 🌍 Air Pollution Forecasting Model  

🚀 **Live Demo:**  
👉 <a href="https://airpollutionmodelproject-cqdzwjpkm888pcyvczevwp.streamlit.app/" target="_blank">Click Here to View the App</a>

</div>


---

## ✨ Core Features

-   **📈 Real-time Prediction:** Instantly predicts AQI from user-provided pollutant data.
-   **📊 Interactive Interface:** A clean and simple UI built with Streamlit for seamless user interaction.
-   **🧠 ML Powered:** Utilizes a trained Scikit-learn model for accurate forecasting.
-   **💡 Feature Insights:** Helps in understanding the impact of different pollutants on air quality.

---

## 🛠️ Technology & Tools

| Category          | Technology                                         |
| ----------------- | -------------------------------------------------- |
| **Language** | `Python`                                           |
| **Web Framework** | `Streamlit`                                        |
| **ML/Data** | `Scikit-learn`, `Pandas`, `NumPy`                  |
| **Visualization** | `Streamlit`                            |
| **File Storage** | `Git LFS (Large File Storage)`                     |

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### **Prerequisites**

-   Python 3.8+
-   Git & Git LFS installed (`git-lfs.github.com`)

### **Installation Steps**

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/sahilmurti07/Air_Pollution_Model_Project.git](https://github.com/sahilmurti07/Air_Pollution_Model_Project.git)
    cd Air_Pollution_Model_Project
    ```

2.  **Pull the large model file:**
    *This is a crucial step to download the machine learning model.*
    ```sh
    git lfs pull
    ```

3.  **Set up a virtual environment:**
    ```sh
    python -m venv venv
    # On Windows:
    venv\Scripts\activate
    # On MacOS/Linux:
    source venv/bin/activate
    ```

4.  **Install required packages:**
    ```sh
    pip install -r requirements.txt
    ```

5.  **Launch the app!**
    ```sh
    streamlit run app.py
    ```
    Navigate to `http://localhost:8501` in your browser.

---

<details>
<summary>🧠 More About The Model</summary>

-   **Model Type:** [e.g., Random Forest Regressor, XGBoost]
-   **Dataset Source:** [e.g., Central Pollution Control Board (CPCB) of India]
-   **Key Features:** `PM2.5`, `PM10`, `NO₂`, `SO₂`, `CO`, `Ozone`
-   **Target Variable:** `AQI`
</details>

<details>
<summary>📁 Project File Structure</summary>



