# 🐍 Gym Master - Python Desktop App (نظام إدارة الجيم)

A modern, high-end Gym Management Desktop Application built with **Python**, **CustomTkinter** (for UI), and **SQLite** (Database).

## 🔥 Features
- **Modern Dark UI** with Arabic RTL support.
- **Member Management**: Add, search, and track members.
- **Subscriptions**: Manage plans (Daily, Monthly, Yearly).
- **Attendance**: Manual or QR Code simulation check-in.
- **POS (Sales)**: Sell products and track inventory.
- **Finance**: Auto-calculated income vs expenses.

## 📂 Project Structure
- `main.py`: The entry point (run this to start).
- `views/`: Contains all screen layouts (Dashboard, Members, etc).
- `database/`: Contains `gym.db` and seed scripts.
- `utils/`: Theme and helpers.

## 🚀 How to Run

1. **Install Dependencies**:
   Open a terminal/command prompt in this folder:
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database** (Optional, already done):
   ```bash
   cd database
   python seed.py
   cd ..
   ```

3. **Run the App**:
   ```bash
   python main.py
   ```

## 🛠 Troubleshooting
- If you see `ModuleNotFoundError`, make sure you ran `pip install`.
- The database `gym.db` is an SQLite file. You can open it with any "DB Browser for SQLite" to inspect raw data.
