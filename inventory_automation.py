"""
Supply Chain Automation System
A Python-based inventory management and automation system for e-commerce operations.

Author: Pedro Balsamao Dias
Project: Supply Chain Systems & Automation Demo
"""

import json
import sqlite3
import smtplib
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests


@dataclass
class Product:
    """Product data structure for inventory management."""
    id: int
    sku: str
    name: str
    supplier: str
    quantity: int
    reorder_point: int
    reorder_quantity: int
    last_updated: str
    status: str = "active"


@dataclass
class Order:
    """Order data structure for supply chain tracking."""
    id: int
    product_sku: str
    quantity: int
    status: str
    created_at: str
    supplier: str
    estimated_delivery: Optional[str] = None


class InventoryManager:
    """
    Core inventory management system with automation capabilities.
    Simulates integration with Baserow/ERP systems.
    """
    
    def __init__(self, db_path: str = "inventory.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database with required tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                supplier TEXT NOT NULL,
                quantity INTEGER DEFAULT 0,
                reorder_point INTEGER DEFAULT 10,
                reorder_quantity INTEGER DEFAULT 50,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Orders table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_sku TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                supplier TEXT NOT NULL,
                estimated_delivery TEXT
            )
        ''')
        
        # Inventory logs for tracking
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS inventory_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_sku TEXT NOT NULL,
                action TEXT NOT NULL,
                quantity_change INTEGER,
                old_quantity INTEGER,
                new_quantity INTEGER,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_product(self, sku: str, name: str, supplier: str, 
                    quantity: int = 0, reorder_point: int = 10,
                    reorder_quantity: int = 50) -> bool:
        """Add new product to inventory."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO products (sku, name, supplier, quantity, 
                                    reorder_point, reorder_quantity)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (sku, name, supplier, quantity, reorder_point, reorder_quantity))
            
            conn.commit()
            conn.close()
            print(f"✓ Product {sku} added successfully")
            return True
            
        except sqlite3.IntegrityError:
            print(f"✗ Product {sku} already exists")
            return False
    
    def update_stock(self, sku: str, quantity_change: int, 
                     action: str = "adjustment") -> bool:
        """Update product stock quantity with audit logging."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get current quantity
        cursor.execute("SELECT quantity FROM products WHERE sku = ?", (sku,))
        result = cursor.fetchone()
        
        if not result:
            print(f"✗ Product {sku} not found")
            conn.close()
            return False
        
        old_quantity = result[0]
        new_quantity = max(0, old_quantity + quantity_change)
        
        # Update product
        cursor.execute('''
            UPDATE products 
            SET quantity = ?, last_updated = CURRENT_TIMESTAMP
            WHERE sku = ?
        ''', (new_quantity, sku))
        
        # Log the change
        cursor.execute('''
            INSERT INTO inventory_logs 
            (product_sku, action, quantity_change, old_quantity, new_quantity)
            VALUES (?, ?, ?, ?, ?)
        ''', (sku, action, quantity_change, old_quantity, new_quantity))
        
        conn.commit()
        conn.close()
        
        print(f"✓ Stock updated: {sku} ({old_quantity} → {new_quantity})")
        return True
    
    def get_low_stock_items(self) -> List[Product]:
        """Identify products below reorder point for automated replenishment."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM products 
            WHERE quantity <= reorder_point AND status = 'active'
        ''')
        
        rows = cursor.fetchall()
        conn.close()
        
        products = []
        for row in rows:
            products.append(Product(
                id=row[0], sku=row[1], name=row[2], supplier=row[3],
                quantity=row[4], reorder_point=row[5],
                reorder_quantity=row[6], last_updated=row[7], status=row[8]
            ))
        
        return products
    
    def generate_purchase_order(self, product: Product) -> Optional[int]:
        """Automatically generate purchase order for low stock item."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        estimated_delivery = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
        
        cursor.execute('''
            INSERT INTO orders (product_sku, quantity, supplier, 
                              estimated_delivery, status)
            VALUES (?, ?, ?, ?, 'pending')
        ''', (product.sku, product.reorder_quantity, product.supplier, 
              estimated_delivery))
        
        order_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"✓ Purchase order #{order_id} created for {product.sku}")
        print(f"  Quantity: {product.reorder_quantity}")
        print(f"  Supplier: {product.supplier}")
        print(f"  Est. Delivery: {estimated_delivery}")
        
        return order_id
    
    def get_inventory_report(self) -> Dict:
        """Generate comprehensive inventory analytics report."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Total products
        cursor.execute("SELECT COUNT(*) FROM products WHERE status = 'active'")
        total_products = cursor.fetchone()[0]
        
        # Low stock count
        cursor.execute('''
            SELECT COUNT(*) FROM products 
            WHERE quantity <= reorder_point AND status = 'active'
        ''')
        low_stock_count = cursor.fetchone()[0]
        
        # Total inventory value estimation
        cursor.execute("SELECT SUM(quantity) FROM products")
        total_units = cursor.fetchone()[0] or 0
        
        # Pending orders
        cursor.execute("SELECT COUNT(*) FROM orders WHERE status = 'pending'")
        pending_orders = cursor.fetchone()[0]
        
        # Recent activity (last 7 days)
        cursor.execute('''
            SELECT COUNT(*) FROM inventory_logs 
            WHERE timestamp >= date('now', '-7 days')
        ''')
        weekly_activity = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            "total_products": total_products,
            "low_stock_items": low_stock_count,
            "total_units": total_units,
            "pending_orders": pending_orders,
            "weekly_activity": weekly_activity,
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def export_to_json(self, filename: str = "inventory_export.json"):
        """Export inventory data to JSON for API integration."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM products WHERE status = 'active'")
        rows = cursor.fetchall()
        
        data = {
            "export_date": datetime.now().isoformat(),
            "total_items": len(rows),
            "products": [dict(row) for row in rows]
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        conn.close()
        print(f"✓ Inventory exported to {filename}")
        return filename


class AutomationEngine:
    """
    Automation engine for supply chain workflows.
    Handles low-stock alerts, reorder automation, and reporting.
    """
    
    def __init__(self, inventory_manager: InventoryManager):
        self.inventory = inventory_manager
    
    def run_automated_checks(self):
        """Execute automated inventory checks and actions."""
        print("\n" + "="*50)
        print("🔍 RUNNING AUTOMATED INVENTORY CHECKS")
        print("="*50)
        
        # Check for low stock items
        low_stock = self.inventory.get_low_stock_items()
        
        if not low_stock:
            print("✓ All stock levels are healthy")
            return
        
        print(f"⚠️  Found {len(low_stock)} items below reorder point:\n")
        
        for product in low_stock:
            print(f"  • {product.sku}: {product.quantity} units "
                  f"(reorder at {product.reorder_point})")
            
            # Auto-generate purchase order
            self.inventory.generate_purchase_order(product)
            print()
    
    def send_alert_notification(self, webhook_url: str = None):
        """Send notification about low stock items (simulated webhook)."""
        low_stock = self.inventory.get_low_stock_items()
        
        if not low_stock:
            return
        
        alert_data = {
            "alert_type": "LOW_STOCK",
            "timestamp": datetime.now().isoformat(),
            "items_count": len(low_stock),
            "items": [
                {"sku": p.sku, "name": p.name, "current_qty": p.quantity}
                for p in low_stock
            ]
        }
        
        # Simulate webhook call
        print("\n📤 Sending alert notification...")
        print(f"Webhook Payload: {json.dumps(alert_data, indent=2)}")
        
        if webhook_url:
            try:
                response = requests.post(
                    webhook_url, 
                    json=alert_data,
                    headers={"Content-Type": "application/json"},
                    timeout=5
                )
                print(f"✓ Webhook sent (Status: {response.status_code})")
            except Exception as e:
                print(f"✗ Webhook failed: {e}")


def demo():
    """Demonstration of the Supply Chain Automation System."""
    print("\n" + "="*60)
    print("🚀 SUPPLY CHAIN AUTOMATION SYSTEM - DEMO")
    print("="*60)
    
    # Initialize system
    manager = InventoryManager()
    automation = AutomationEngine(manager)
    
    # Add sample products
    print("\n📦 Adding products to inventory...")
    print("-"*40)
    
    sample_products = [
        ("VIT-C-1000", "Vitamin C 1000mg", "Supplier A", 150, 50, 200),
        ("PROB-30", "Probiotic Complex", "Supplier B", 8, 10, 100),
        ("OMEGA-3", "Omega-3 Fish Oil", "Supplier A", 25, 20, 150),
        ("MULTI-VIT", "Multivitamin", "Supplier C", 5, 15, 100),
        ("COLLAGEN", "Collagen Powder", "Supplier B", 200, 30, 150),
    ]
    
    for sku, name, supplier, qty, reorder_point, reorder_qty in sample_products:
        manager.add_product(sku, name, supplier, qty, reorder_point, reorder_qty)
    
    # Show initial inventory
    print("\n📊 Initial Inventory Report:")
    print("-"*40)
    report = manager.get_inventory_report()
    for key, value in report.items():
        print(f"  {key}: {value}")
    
    # Simulate sales (reduce stock)
    print("\n🛒 Simulating sales transactions...")
    print("-"*40)
    manager.update_stock("PROB-30", -5, "sale")  # Now at 3 (below reorder)
    manager.update_stock("MULTI-VIT", -10, "sale")  # Now at -5 (critical)
    manager.update_stock("OMEGA-3", -10, "sale")  # Now at 15 (healthy)
    
    # Run automation
    automation.run_automated_checks()
    
    # Send alerts
    automation.send_alert_notification()
    
    # Export data
    print("\n💾 Exporting inventory data...")
    print("-"*40)
    manager.export_to_json()
    
    # Final report
    print("\n📊 Final Inventory Report:")
    print("-"*40)
    final_report = manager.get_inventory_report()
    for key, value in final_report.items():
        print(f"  {key}: {value}")
    
    print("\n" + "="*60)
    print("✅ DEMO COMPLETED SUCCESSFULLY")
    print("="*60)


if __name__ == "__main__":
    demo()
