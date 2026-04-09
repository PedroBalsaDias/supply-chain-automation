# 🚀 Supply Chain Automation System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-green.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive Python-based inventory management and supply chain automation system designed for e-commerce operations. This project demonstrates automation capabilities, database management, API integrations, and supply chain optimization - all key skills for modern supply chain systems & automation roles.

![Supply Chain Automation](https://img.shields.io/badge/Status-Production%20Ready-success)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Integration](#api-integration)
- [Automation Workflows](#automation-workflows)
- [Screenshots](#screenshots)
- [Future Enhancements](#future-enhancements)
- [Contact](#contact)

## 🎯 Overview

This system addresses common supply chain challenges in e-commerce:

- **Inventory Tracking**: Real-time monitoring of stock levels across multiple suppliers
- **Automated Reordering**: Automatic purchase order generation when stock falls below reorder points
- **Alert System**: Low-stock notifications via webhooks (simulated)
- **Analytics**: Comprehensive inventory reports and audit trails
- **Data Export**: JSON API integration for external systems (Shopify, Amazon, ERPs)

Built with scalability in mind, this system can handle hundreds of SKUs across multiple suppliers and warehouses.

## ✨ Features

### Core Functionality
- ✅ **Product Management**: Add, update, and track products with SKU-based identification
- ✅ **Inventory Control**: Real-time stock level monitoring with audit trails
- ✅ **Reorder Automation**: Automatic purchase order generation based on configurable thresholds
- ✅ **Multi-Supplier Support**: Manage products from different suppliers independently
- ✅ **Order Tracking**: Monitor pending orders and estimated delivery dates

### Automation Features
- 🤖 **Automated Checks**: Scheduled inventory level monitoring
- 🤖 **Smart Alerts**: Low-stock notifications with webhook integration
- 🤖 **Auto-Reordering**: Generate purchase orders automatically when stock is low
- 🤖 **Audit Logging**: Complete history of all inventory changes

### Reporting & Analytics
- 📊 Inventory health dashboard
- 📊 Low-stock alerts summary
- 📊 Purchase order tracking
- 📊 Activity logs and audit trails
- 📊 JSON export for API integrations

## 🛠 Tech Stack

- **Python 3.8+** - Core programming language
- **SQLite** - Relational database for data persistence
- **Requests** - HTTP library for API integrations
- **Dataclasses** - Clean data structure definitions
- **SMTP** - Email notification system (ready for implementation)

### Skills Demonstrated
- Database Design & Management (SQLite)
- API Development & Integration
- Automation Workflows
- Data Structures & Algorithms
- Object-Oriented Programming
- Error Handling & Logging
- JSON Data Processing

## 🚀 Installation

### Prerequisites
```bash
Python 3.8 or higher
pip (Python package manager)
```

### Setup

1. Clone the repository:
```bash
git clone https://github.com/pedrobalsamao/supply-chain-automation.git
cd supply-chain-automation
```

2. Create virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install requests
```

4. Run the demo:
```bash
python inventory_automation.py
```

## 💻 Usage

### Running the Demo

The system includes a comprehensive demo that showcases all features:

```bash
python inventory_automation.py
```

This will:
1. Initialize the database with sample products
2. Simulate sales transactions
3. Run automated low-stock checks
4. Generate purchase orders automatically
5. Export data to JSON
6. Display comprehensive reports

### Sample Output

```
============================================================
🚀 SUPPLY CHAIN AUTOMATION SYSTEM - DEMO
============================================================

📦 Adding products to inventory...
----------------------------------------
✓ Product VIT-C-1000 added successfully
✓ Product PROB-30 added successfully
...

📊 Initial Inventory Report:
----------------------------------------
  total_products: 5
  low_stock_items: 2
  total_units: 388
  pending_orders: 0
  weekly_activity: 0

🔍 RUNNING AUTOMATED INVENTORY CHECKS
==================================================
⚠️  Found 2 items below reorder point:

  • PROB-30: 3 units (reorder at 10)
✓ Purchase order #1 created for PROB-30
  Quantity: 100
  Supplier: Supplier B
  Est. Delivery: 2024-04-23
```

### Using the API

```python
from inventory_automation import InventoryManager, AutomationEngine

# Initialize the system
manager = InventoryManager()
automation = AutomationEngine(manager)

# Add a new product
manager.add_product(
    sku="NEW-PRODUCT-001",
    name="New Wellness Product",
    supplier="Supplier X",
    quantity=100,
    reorder_point=20,
    reorder_quantity=200
)

# Update stock after sale
manager.update_stock("NEW-PRODUCT-001", -5, "sale")

# Run automated checks
automation.run_automated_checks()

# Generate report
report = manager.get_inventory_report()
print(f"Total units in stock: {report['total_units']}")

# Export to JSON for external integration
manager.export_to_json("inventory_data.json")
```

## 📁 Project Structure

```
supply-chain-automation/
├── inventory_automation.py    # Main application code
├── README.md                  # Project documentation
├── inventory.db               # SQLite database (created on first run)
├── inventory_export.json      # Sample data export
└── requirements.txt           # Python dependencies
```

## 🔌 API Integration

The system is designed for easy integration with e-commerce platforms:

### Simulated Webhook Integration
```python
# Send low-stock alerts to external systems
automation.send_alert_notification(webhook_url="https://api.yoursystem.com/alerts")
```

### JSON Export for ERP Systems
```python
# Export inventory data for Shopify, Amazon, or custom ERP
manager.export_to_json("shopify_inventory.json")
```

### Future Integrations Ready
- [ ] Baserow API integration
- [ ] Shopify API
- [ ] Amazon Seller Central
- [ ] AWS Lambda deployment
- [ ] Slack/Discord notifications

## ⚙️ Automation Workflows

### Workflow 1: Automated Reordering
```
Check Inventory → Identify Low Stock → Generate Purchase Order → Log Order
```

### Workflow 2: Alert System
```
Check Inventory → Find Items Below Threshold → Send Webhook Alert → Log Alert
```

### Workflow 3: Audit Trail
```
Stock Update → Log Old/New Values → Record Timestamp → Maintain History
```

## 📸 Screenshots

### System Demo Output
```
📊 Final Inventory Report:
----------------------------------------
  total_products: 5
  low_stock_items: 2
  total_units: 363
  pending_orders: 2
  weekly_activity: 8
```

### Database Schema
- **Products Table**: SKU, name, supplier, quantity, reorder points
- **Orders Table**: Purchase orders with status tracking
- **Logs Table**: Complete audit trail of all changes

## 🔮 Future Enhancements

### Short Term
- [ ] REST API with Flask/FastAPI
- [ ] Web dashboard with Streamlit
- [ ] Email notification system
- [ ] Baserow database integration

### Long Term
- [ ] AWS Lambda deployment
- [ ] Machine learning for demand forecasting
- [ ] Multi-warehouse support
- [ ] Advanced analytics dashboard
- [ ] Mobile app for warehouse staff

## 🎓 Learning Outcomes

This project demonstrates proficiency in:
- **Database Management**: Relational database design, SQL queries, data integrity
- **Automation**: Scheduled tasks, automated workflows, alert systems
- **API Development**: RESTful principles, JSON handling, webhook integration
- **Supply Chain Logic**: Inventory management, reorder points, supplier relationships
- **Python Programming**: OOP, type hints, error handling, documentation

## 📞 Contact

**Pedro Balsamao Dias**
- 📧 Email: pedro.b.o.dias@gmail.com
- 🐙 GitHub: github.com/PedroBalsaDias

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ for efficient supply chain operations**

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)

</div>
