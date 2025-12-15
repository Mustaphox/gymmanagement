# Gym Master v2 - Complete Python Desktop Enterprise App

A comprehensive gym management system built with Python, CustomTkinter, and SQLite.

## ✅ Status: FULLY OPERATIONAL

All pages and functions are working correctly. All database issues have been resolved.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Database (First Time Only)
```bash
python seed.py
```

### 3. Run Application
```bash
python main.py
```

### 4. Login
- **Username:** `admin`
- **Password:** `password`

## 📋 Features Implemented

### ✅ Core Modules
- **Login System** - Secure authentication with bcrypt
- **Dashboard** - Live statistics, revenue tracking, low stock alerts, sales charts
- **Members Management** - Full CRUD operations, search, status tracking
- **Subscriptions** - Create, renew, delete subscriptions with pricing plans
- **Attendance** - Check-in/out system, QR code generation, attendance history
- **POS (Point of Sale)** - Product management, sales processing, inventory tracking
- **Finance** - Income/expense tracking, financial reports

### ✅ Additional Features
- **Trainers** - Trainer management
- **Equipment** - Equipment tracking
- **Employees** - Staff management
- **Workout Plans** - Exercise management
- **Nutrition Plans** - Dietary tracking
- **Settings** - System configuration
- **Backup** - Data backup functionality

## 🗂️ Project Structure

```
gym_app/
├── main.py                 # Application entry point
├── database.py             # Database connection and queries
├── schema.sql              # Database schema
├── seed.py                 # Sample data seeder
├── requirements.txt        # Python dependencies
├── gym.db                  # SQLite database
├── gui/                    # All UI frames/pages
│   ├── login.py
│   ├── dashboard.py
│   ├── members.py
│   ├── subscriptions.py
│   ├── attendance.py
│   ├── pos.py
│   ├── pos_products.py
│   ├── pos_sales.py
│   ├── finance.py
│   └── ... (other modules)
├── utils/                  # Helper functions
│   ├── helpers.py
│   └── charts.py
└── assets/                 # Icons and images
```

## 🔧 Recent Fixes Applied

### Database Schema
- ✅ Added missing columns to `attendance` table (trainer_id, duration_minutes, source)
- ✅ Added missing columns to `products` table (cost_price, sku, low_stock_limit)

### Error Handling
- ✅ Fixed `execute_query()` to return empty lists instead of None
- ✅ Added defensive checks in all GUI modules
- ✅ Prevented "NoneType is not iterable" errors

### Page-Specific Fixes
- ✅ Dashboard - Fixed low stock alerts
- ✅ Attendance - Fixed history loading
- ✅ POS - Fixed product listing and sales
- ✅ Members - Fixed member listing
- ✅ Subscriptions - Fixed subscription display

## 🧪 Testing

Run the test suite to verify all functionality:

```bash
python test_database.py
```

Add sample products for testing:

```bash
python add_sample_products.py
```

## 📊 Database Schema

### Main Tables
- `users` - System users and staff
- `members` - Gym members
- `subscriptions` - Membership subscriptions
- `attendance` - Check-in/out records
- `products` - POS inventory
- `sales` - Sales transactions
- `sale_items` - Sales line items
- `expenses` - Financial expenses
- `equipment` - Gym equipment
- `exercises` - Workout exercises

## 🎨 UI Features

- **RTL Support** - Right-to-left layout for Arabic text
- **Dark Theme** - Modern dark mode interface
- **Responsive Design** - Adapts to different screen sizes
- **Color Scheme** - Professional red (#E50914) accent color

## 📝 Notes

- Default currency display: SAR (can be customized)
- Database: SQLite (gym.db)
- All passwords are hashed with bcrypt
- QR codes generated for member check-in
- Automatic low stock alerts

## 🛠️ Troubleshooting

If you encounter any issues:

1. **Database errors:** Run `python fix_database.py` to apply migrations
2. **Missing data:** Run `python seed.py` to reset with sample data
3. **Import errors:** Ensure all dependencies are installed with `pip install -r requirements.txt`

## 📄 Additional Documentation

- `FIXES_APPLIED.md` - Detailed list of all fixes and changes
- `schema.sql` - Complete database schema
- `test_database.py` - Comprehensive test suite

## 🔐 Security

- Passwords stored with bcrypt hashing
- SQL injection prevention with parameterized queries
- Foreign key constraints enabled

## 💡 Tips

- Use the search functionality in each module for quick filtering
- Double-click items in tables to edit
- QR codes can be scanned for quick member check-in
- Dashboard updates automatically with live data

---

**Version:** 2.0  
**Status:** Production Ready  
**Last Updated:** December 2025

