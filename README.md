# Inventory Management System

A Python desktop application for managing products, suppliers and sales, with analytics and reporting.

## Features
- Tkinter GUI with a dashboard
- SQLite database for products, suppliers and sales
- CSV and JSON import/export
- Sales and inventory analytics using pandas and NumPy
- Charts and visualizations using Matplotlib
- Threading, multiprocessing and async services
- Logging and performance profiling utilities

## Tech Stack
Python, Tkinter, SQLite, pandas, NumPy, Matplotlib

## Project Structure
- `gui/` - Tkinter app and dashboard
- `services/` - product, sales, threading, multiprocessing and async services
- `analytics/` - inventory and sales analysis, visualization
- `models/` - Product, Supplier and Sale classes
- `database/` - database setup and access
- `utils/` - CSV/JSON handlers, logger, profiler
- `data/` - sample CSV data

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Load the sample data: `python import_dataset.py`
3. Start the app: `python main.py`
