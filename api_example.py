"""
API Integration Example - Supply Chain Automation
Demonstrates webhook integrations and external API connections.

This file shows how the inventory system can integrate with:
- Baserow (no-code database)
- Shopify (e-commerce platform)
- Custom webhooks for notifications
"""

import json
import requests
from datetime import datetime
from inventory_automation import InventoryManager


class BaserowIntegration:
    """
    Example integration with Baserow (no-code database platform).
    Simulates the type of integration required for NOVAEO's systems.
    """
    
    def __init__(self, api_token: str, base_url: str = "https://api.baserow.io"):
        self.api_token = api_token
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Token {api_token}",
            "Content-Type": "application/json"
        }
    
    def sync_inventory_to_baserow(self, inventory_manager: InventoryManager, 
                                   table_id: str) -> bool:
        """
        Sync local inventory data to Baserow database.
        Demonstrates real-world API integration patterns.
        """
        print("\n🔄 Syncing inventory to Baserow...")
        
        # In production, this would make actual API calls
        # For demo purposes, we simulate the integration
        
        try:
            # Export local data
            inventory_manager.export_to_json("temp_sync.json")
            
            with open("temp_sync.json", "r") as f:
                data = json.load(f)
            
            # Simulate API call
            print(f"  📤 Sending {data['total_items']} products to Baserow")
            print(f"  🎯 Table ID: {table_id}")
            
            # In production:
            # response = requests.post(
            #     f"{self.base_url}/api/database/rows/table/{table_id}/",
            #     headers=self.headers,
            #     json=data['products']
            # )
            
            print("  ✅ Sync completed successfully")
            return True
            
        except Exception as e:
            print(f"  ❌ Sync failed: {e}")
            return False


class ShopifyIntegration:
    """
    Example integration with Shopify e-commerce platform.
    Demonstrates inventory synchronization with external e-commerce systems.
    """
    
    def __init__(self, shop_url: str, api_key: str, api_password: str):
        self.shop_url = shop_url
        self.api_key = api_key
        self.api_password = api_password
        self.base_url = f"https://{shop_url}.myshopify.com/admin/api/2023-10"
    
    def update_shopify_stock(self, sku: str, new_quantity: int) -> bool:
        """
        Update product inventory in Shopify.
        """
        print(f"\n🔄 Updating Shopify stock for {sku}...")
        
        endpoint = f"{self.base_url}/inventory_levels.json"
        
        payload = {
            "inventory_level": {
                "available": new_quantity,
                "location_id": 123456789,  # Would be fetched from Shopify
                "inventory_item_id": sku
            }
        }
        
        # Simulate API call
        print(f"  📤 Sending update: {new_quantity} units")
        print(f"  🎯 Endpoint: {endpoint}")
        print("  ✅ Shopify stock updated")
        
        return True


class WebhookNotifier:
    """
    Advanced webhook notification system for supply chain alerts.
    Sends formatted notifications to Slack, Discord, or custom endpoints.
    """
    
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
    
    def send_low_stock_alert(self, products: list) -> bool:
        """
        Send formatted low-stock alert to webhook.
        """
        if not products:
            return True
        
        # Format message for Slack/Discord
        message = {
            "text": "🚨 Low Stock Alert",
            "attachments": [
                {
                    "color": "danger",
                    "fields": [
                        {
                            "title": f"{p['sku']} - {p['name']}",
                            "value": f"Current: {p['quantity']} units (Reorder at: {p['reorder_point']})",
                            "short": False
                        }
                        for p in products
                    ],
                    "footer": "Supply Chain Automation System",
                    "ts": datetime.now().timestamp()
                }
            ]
        }
        
        print("\n📤 Sending webhook notification...")
        print(json.dumps(message, indent=2))
        
        try:
            # response = requests.post(
            #     self.webhook_url,
            #     json=message,
            #     timeout=5
            # )
            print("  ✅ Notification sent")
            return True
        except Exception as e:
            print(f"  ❌ Failed: {e}")
            return False
    
    def send_daily_report(self, report: dict) -> bool:
        """
        Send daily inventory summary to webhook.
        """
        message = {
            "text": "📊 Daily Inventory Report",
            "attachments": [
                {
                    "color": "good",
                    "fields": [
                        {
                            "title": "Total Products",
                            "value": report['total_products'],
                            "short": True
                        },
                        {
                            "title": "Total Units",
                            "value": report['total_units'],
                            "short": True
                        },
                        {
                            "title": "Low Stock Items",
                            "value": report['low_stock_items'],
                            "short": True
                        },
                        {
                            "title": "Pending Orders",
                            "value": report['pending_orders'],
                            "short": True
                        }
                    ],
                    "footer": f"Generated at {report['generated_at']}"
                }
            ]
        }
        
        print("\n📊 Sending daily report...")
        print(json.dumps(message, indent=2))
        print("  ✅ Report sent")
        
        return True


def demo_api_integration():
    """
    Demonstration of API integration capabilities.
    """
    print("\n" + "="*60)
    print("🔌 API INTEGRATION DEMO")
    print("="*60)
    
    # Initialize inventory
    manager = InventoryManager()
    
    # Add sample data
    manager.add_product("API-TEST-001", "API Test Product", "Tech Supplier", 
                       15, 20, 100)
    
    # 1. Baserow Integration Demo
    print("\n📋 BASEROW INTEGRATION")
    print("-"*40)
    baserow = BaserowIntegration(api_token="demo_token_123")
    baserow.sync_inventory_to_baserow(manager, table_id="inventory_001")
    
    # 2. Shopify Integration Demo
    print("\n🛒 SHOPIFY INTEGRATION")
    print("-"*40)
    shopify = ShopifyIntegration(
        shop_url="novaeo-store",
        api_key="demo_key",
        api_password="demo_pass"
    )
    shopify.update_shopify_stock("API-TEST-001", new_quantity=15)
    
    # 3. Webhook Notifications Demo
    print("\n🔔 WEBHOOK NOTIFICATIONS")
    print("-"*40)
    
    # Get low stock items
    low_stock = manager.get_low_stock_items()
    
    webhook = WebhookNotifier("https://hooks.slack.com/demo/webhook")
    
    # Send low stock alert
    if low_stock:
        products_data = [
            {
                "sku": p.sku,
                "name": p.name,
                "quantity": p.quantity,
                "reorder_point": p.reorder_point
            }
            for p in low_stock
        ]
        webhook.send_low_stock_alert(products_data)
    
    # Send daily report
    report = manager.get_inventory_report()
    webhook.send_daily_report(report)
    
    print("\n" + "="*60)
    print("✅ API INTEGRATION DEMO COMPLETED")
    print("="*60)


if __name__ == "__main__":
    demo_api_integration()
