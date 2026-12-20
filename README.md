
# 📦 AI Inventory Management Assistant

A Python-based inventory management application that helps businesses manage warehouse stock, track inventory transactions, and monitor stock levels through an interactive dashboard.

## 🚀 Project Overview

The AI Inventory Management Assistant combines Python, SQLite, and Streamlit to simplify inventory operations.

It also includes a free offline assistant that answers predefined inventory questions using live database information.

## ✨ Features

- 📊 Interactive inventory dashboard
- 📦 Add and manage products
- 📥 Receive stock
- 📤 Dispatch stock
- ⚠️ Low stock monitoring
- 📋 Stock transaction history
- 📈 Inventory charts and reports
- 🤖 Free offline inventory assistant
- 💾 SQLite database storage

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| Streamlit | Web dashboard |
| Pandas | Data processing |
| Plotly | Interactive charts |

## 📁 Project Structure

```text
AI-Inventory-Management-Assistant/
│
├── app.py
├── main.py
├── database.py
├── ai_assistant.py
├── inventory.db
├── README.md
├── requirements.txt
├── .gitignore
└── .env
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI-Inventory-Management-Assistant
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## 🤖 Offline Assistant Examples

You can ask questions such as:

- Which products are running low?
- What is my total inventory value?
- Which product has the highest stock?
- Show all products.
- Show transaction history.

The assistant analyses inventory information directly from the SQLite database without requiring paid API credits.

## 📊 Main Modules

**Dashboard:** Displays stock quantities, inventory value, product charts, and low-stock counts.

**Product Management:** Allows users to add new products and manage inventory.

**Stock Operations:** Records incoming and outgoing stock.

**Transaction History:** Tracks stock movements.

**Offline Assistant:** Answers supported inventory questions using Python.

## 🎯 Project Objective

The objective of this project is to develop a practical inventory management solution using Python and database technologies while applying programming and data analysis skills to a real-world warehouse management problem.

## 👨‍💻 Developer

**Abhinandhan**

B.Com Graduate | Aspiring Generative AI Developer

GitHub: https://github.com/Abinandhan1774

---

⭐ If you find this project useful, consider giving it a star!
