<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=00bf72&height=200&section=header&text=AgriPredict&fontSize=70&fontAlignY=35&desc=Data-driven%20Agriculture%20Yield%20Prediction&descAlignY=55&descAlign=50" />

  <a href="https://github.com/AbrarAli256/AgriPredict"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00BF72&center=true&vCenter=true&width=435&lines=Crop+Yield+Prediction;Market+Price+Forecasting;Pest+%26+Disease+Detection;Intelligent+Farm+Analytics" alt="Typing SVG" /></a>

  <p align="center">
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
    <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" />
    <img src="https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  </p>
</div>

---

## 🌾 1. Problem Statement
Agriculture is the backbone of many economies, yet farmers often face significant challenges due to unpredictable weather patterns, fluctuating market prices, and pest infestations. Lack of data-driven insights leads to suboptimal crop choices, inefficient resource usage, and financial losses. Traditional methods of farming rely heavily on intuition and historical norms, which are becoming less reliable due to climate change. There is a need for an integrated digital solution that empowers farmers with precise predictions and actionable intelligence.

## 🚀 2. Introduction
The **Agriculture Yield Prediction System** is a comprehensive web-based application designed to assist farmers and agricultural stakeholders. It leverages **Machine Learning (ML)** for predictive analytics, **Data Structures and Algorithms (DSA)** for efficient data processing, and modern web technologies to provide a seamless user experience. The system offers features like crop yield prediction, price forecasting, pest detection, and real-time network monitoring for farm connectivity.

## 🎯 3. Objective
The primary objectives of this project are:
*   To predict **Crop Yield** based on historical data, weather patterns, and soil quality.
*   To forecast **Crop Prices** to help farmers decide the best time to sell.
*   To provide **Pest & Disease Detection** capabilities (placeholder/infrastructure).
*   To offer an **Admin Dashboard** for managing users, farms, and system analytics.
*   To demonstrate the practical application of **DSA** in optimizing system performance.
*   To ensure robust **Networking** monitoring for deployed farm IoT devices.

## 🌍 4. Project Scope
The scope of this project extends to:
*   **District-wise Intelligence:** Tailored predictions for specific districts (e.g., Faisalabad, Lahore, Sargodha).
*   **Market Analytics:** Analyzing trends for crops like Wheat, Rice, Cotton, Maize, and Sugarcane.
*   **User Management:** Secure authentication and role-based access (Admin, Farmer).
*   **Interactive Dashboard:** Visualizing data using charts and graphs.
*   **System Optimization:** Implementing custom DSA (Linked Lists, Trees, Graphs) for specific backend tasks.

## ⚖️ 5. Comparison with Other Agricultural Apps

| Feature | **This Project** | **Plantix (Example)** | **Traditional Methods** |
| :--- | :--- | :--- | :--- |
| **Focus** | Integrated (Yield, Price, Network, Admin) | Disease Diagnosis | Intuition & Experience |
| **Prediction** | **Yield & Price ML Models** | Image-based Diagnosis | N/A |
| **Tech Stack** | Modern Web (React + Flask) | Mobile App | Paper/Manual Records |
| **Customization** | District-specific (Punjab focus) | Global | Local |
| **Performance** | Optimized with Custom DSA | General Purpose | Slow |

## ⚙️ 6. Backend Architecture & Files
The backend is built using **Flask (Python)** and allows for modular development using Blueprints.

### Key Directories & Files:
*   **`app.py`**: The entry point of the application. It initializes the Flask app, database connection, CORS, and registers all Blueprints (routes).
*   **`config.py`**: Manages configuration settings like Database URIs and Secret Keys.
*   **`models.py`**: Defines the Database Schema using **SQLAlchemy**. Includes models for `User`, `Farm`, `Prediction`, `NetworkMetric`, etc.
*   **`routes/`**: Contains API endpoints separated by functionality:
    *   `auth.py`: Login/Signup.
    *   `predictions.py`: Endpoints for running ML models (yield, price).
    *   `admin.py`: Administrative tasks.
    *   `dashboard.py`: Data aggregation for the frontend dashboard.
*   **`services/`**: Business logic layer.
    *   `weather_service.py`: Fetches or processes weather data.
    *   `network_monitor.py`: Manages network topology and metrics.
*   **`utils/`**: Utility scripts.
    *   `dsa.py`: **Crucial file** containing all custom DSA implementations.

## 🧠 7. Machine Learning (ML) Models
The project uses **Scikit-Learn** and **Pandas** for predictive modeling. The training logic is located in `train_models.py` and `backend/ml_models/`.

1.  **Crop Yield Model (`CropYieldModel`)**:
    *   **Goal**: Predict production stats.
    *   **Algorithm**: Likely **Random Forest** or **Decision Tree** Regressor (based on structure).
    *   **Input**: District, Year, Rainfall, Temperature, Crop Type, Soil Quality.
    *   **Output**: Predicted Yield per area.
    
2.  **Crop Price Model (`CropPriceModel`)**:
    *   **Goal**: Forecast market prices.
    *   **Logic**: Uses historical price trends to predict future values.

3.  **Pest Disease Model**:
    *   **Goal**: Classify crop diseases.
    *   **Status**: Structure implemented for deep learning integration (`.h5` save format).

## 🧮 8. Data Structures & Algorithms (DSA)
This project makes extensive usage of custom DSA implementations located in `backend/utils/dsa.py` to optimize various logical operations:

*   **Doubly Linked List / Linked List**: Used for managing sequences of data where insertion/deletion efficiency is required.
*   **Circular Queue**: Implemented for buffering streaming data (e.g., recent notifications or logs).
*   **Stack**: Used for **Undo/Redo** operations in the admin panel or graph navigations.
*   **Graph**: Used in `NetworkMonitor` to model the **Network Topology** (Regions connected to each other). Algorithms like **BFS (Breadth-First Search)** are used to check reachability.
*   **Binary Search**: Implemented to quickly find records in sorted datasets (e.g., searching for a specific district or crop record).
*   **Sorting Algorithms**:
    *   **Quick Sort**: Used for sorting large datasets (e.g., leaderboard or high-yield districts).
    *   **Merge Sort**: Used for stable sorting requirements.
*   **LRU Cache (Least Recently Used)**: Implemented manually to cache user sessions or frequent API responses for performance.
*   **Trees (Decision Tree)**: A manual implementation of a decision tree structure is used to demonstrate how the ML logic works under the hood.
*   **KMP Algorithm (Knuth-Morris-Pratt)**: Used for efficient **String Pattern Matching** (e.g., searching within text logs or descriptions).

## 📡 9. Networking
The system employs networking concepts in two main areas:

1.  **Frontend-Backend Communication**:
    *   The Frontend uses the **Fetch API** (wrapped in `frontend/src/services/api.ts`) to communicate with the Flask Backend.
    *   It handles **HTTP Methods** (GET, POST, PUT, DELETE).
    *   Includes **Token-based Authentication** (Bearer Token) in headers for security.

2.  **Network Monitoring Module (`backend/services/network_monitor.py`)**:
    *   Simulates and monitors a **Network Topology** of farms/regions.
    *   Uses a **Graph Data Structure** to represent regions (Nodes) and connections (Edges).
    *   Tracks metrics like **Latency**, **Packet Loss**, and **ISP Performance**.
    *   Uses **BFS** to determine if a region is reachable from a central server.

## 💻 10. Frontend Architecture
The frontend is built with **React**, **Vite**, and **Tailwind CSS**.

### Key Areas:
*   **`src/pages/`**: detailed views for `Dashboard`, `Login`, `Signup`, `Predictions`, `Market`, and `Admin`.
*   **`src/components/`**: Reusable UI elements (Buttons, Cards, Charts).
*   **`src/services/`**: logic for external communication (`api.ts`).
*   **`src/contexts/`**: State management (e.g., `AuthContext` for user login state).

## 🛠️ 11. Tech Stack & Justification

### **Backend: Python & Flask**
*   **Why?** Python is the native language of AI/ML. Flask is lightweight, easy to extend, and integrates seamlessly with Scikit-learn models.

### **Frontend: React & Vite**
*   **Why?** React provides a component-based architecture for a dynamic UI. Vite offers lightning-fast build times.

### **Styling: Tailwind CSS**
*   **Why?** Utility-first CSS allows for rapid UI development with a modern, clean aesthetic without writing custom CSS files.

### **Database: SQLite (Dev) / SQLAlchemy**
*   **Why?** Lightweight and zero-configuration for development, easily scalable to PostgreSQL/MySQL in production.

### **ML & Data: Pandas, Scikit-Learn**
*   **Why?** Industry standards for data manipulation and classical machine learning algorithms.

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=00bf72&height=100&section=footer" />
</div>
