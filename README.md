# 💰 Smart Budget Planner (0/1 Knapsack Dynamic Programming)

A practical Dynamic Programming optimization tool designed to solve real-world budget allocation problems. Given a fixed budget and a list of candidate items—each with a **cost** and a **priority value**—the system selects the optimal combination of items that maximizes total priority without exceeding the available budget.

---

## 🧠 Algorithmic Overview

This project implements the classic **0/1 Knapsack Problem** using **Bottom-Up Dynamic Programming (Tabulation)**:

1. **DP State (`dp[i][w]`):** Represents the maximum total priority achievable using the first `i` items with a budget capacity of `w`.
2. **Base Case:** When `i = 0` (no items) or `w = 0` (zero budget), `dp[i][w] = 0`.
3. **Recurrence Relation:**
   - If `cost[i] > w`: The item cannot be afforded, so `dp[i][w] = dp[i-1][w]`.
   - If `cost[i] <= w`: We take the maximum of excluding or including the item:
     $$dp[i][w] = \max\Big(dp[i-1][w], \;\; \text{priority}[i] + dp[i-1][w - \text{cost}[i]]\Big)$$
4. **Solution Reconstruction (Backtracking):** Traces backward from `dp[N][W]` to identify the exact items chosen in the optimal subset.

### Complexity Analysis
- **Time Complexity:** $O(N \times W)$, where $N$ is the number of items and $W$ is the total budget.
- **Space Complexity:** $O(N \times W)$ to store the full DP table for solution backtracking.

---

## 📁 Project Structure

```text
smart-budget-planner-dp/
├── dp_solver.py       # Pure Python core 0/1 Knapsack DP engine & backtracking logic
├── app.py             # Interactive Streamlit web interface & DP table visualizer
├── requirements.txt   # Required Python dependencies (streamlit, pandas)
└── README.md          # Project documentation and setup instructions
```

---

## 🚀 Getting Started & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Tiba-Graduation-Project/smart-budget-planner-dp.git
cd smart-budget-planner-dp
```

---

### Option A: Running with Conda (Recommended if using Anaconda/Miniconda)

1. **Create a new Conda environment:**
   ```bash
   conda create -n budget_dp python=3.11 -y
   ```
2. **Activate the environment:**
   ```bash
   conda activate budget_dp
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

### Option B: Running with Standard Python (`venv`)

1. **Create a virtual environment:**
   - **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 How to Run the Application

### 1. Run the Interactive GUI (Streamlit)
Launch the web interface to add/edit items dynamically and inspect the generated DP matrix:
```bash
streamlit run app.py
```
The application will automatically open in your browser at `http://localhost:8501`.

### 2. Run the Core Algorithm Only (CLI / Terminal)
To test the pure Python `0/1 Knapsack` solver directly in the terminal without the GUI:
```bash
python dp_solver.py
```

---

## ✨ Key Features
- **Pure Python Core Engine:** Clean, readable, and dependency-free implementation of Bottom-Up DP in `dp_solver.py`.
- **Interactive Product Editor:** Add, modify, or remove products and adjust the total budget in real time.
- **DP Table Visualization:** Expandable matrix view displaying every `dp[i][w]` cell calculation for easy verification and academic demonstration.