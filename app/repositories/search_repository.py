from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.product_model import Product
from app.models.customer_model import Customer
from app.models.vendor_model import Vendor
from app.models.inventory_model import Inventory
from app.models.purchase_model import Purchase
from app.models.sales_order_model import SalesOrder
from app.models.shipment_model import Shipment
from app.models.search_analytics_model import SearchAnalytics


class SearchRepository:

   def global_search(
    self,
    db: Session,
    query: str
):

    search = f"%{query}%"

    # ---------------- Products ----------------
    products = (
        db.query(Product)
        .filter(
            or_(
                Product.name.ilike(search),
                Product.description.ilike(search),
                Product.sku.ilike(search)
            )
        )
        .all()
    )

    # ---------------- Customers ----------------
    customers = (
        db.query(Customer)
        .filter(
            or_(
                Customer.company_name.ilike(search),
                Customer.contact_person.ilike(search),
                Customer.email.ilike(search),
                Customer.phone.ilike(search),
                Customer.city.ilike(search),
                Customer.status.ilike(search)
            )
        )
        .all()
    )

    # ---------------- Vendors ----------------
    vendors = (
        db.query(Vendor)
        .filter(
            or_(
                Vendor.name.ilike(search),
                Vendor.contact_person.ilike(search),
                Vendor.email.ilike(search),
                Vendor.phone.ilike(search)
            )
        )
        .all()
    )

    # ---------------- Inventory ----------------
    inventory = (
        db.query(Inventory)
        .join(Product)
        .filter(
            or_(
                Product.name.ilike(search),
                Product.sku.ilike(search),
                Inventory.status.ilike(search)
            )
        )
        .all()
    )

    # ---------------- Purchases ----------------
    purchases = (
        db.query(Purchase)
        .filter(
            Purchase.status.ilike(search)
        )
        .all()
    )

    # ---------------- Sales Orders ----------------
    sales_orders = (
        db.query(SalesOrder)
        .filter(
            SalesOrder.status.ilike(search)
        )
        .all()
    )

    # ---------------- Shipments ----------------
    shipments = (
        db.query(Shipment)
        .filter(
            Shipment.status.ilike(search)
        )
        .all()
    )

    # ---------------- Analytics ----------------
    analytics = SearchAnalytics(
        keyword=query,
        total_results=
            len(products)
            + len(customers)
            + len(vendors)
            + len(inventory)
            + len(purchases)
            + len(sales_orders)
            + len(shipments)
    )

    db.add(analytics)
    db.commit()

    return {
    "products": [
        {
            "id": p.id,
            "name": p.name,
            "module": "Product"
        }
        for p in products
    ],

    "customers": [
        {
            "id": c.id,
            "name": c.company_name,
            "module": "Customer"
        }
        for c in customers
    ],

    "vendors": [
        {
            "id": v.id,
            "name": v.name,
            "module": "Vendor"
        }
        for v in vendors
    ],

    "inventory": [
        {
            "id": i.id,
            "name": i.product.name,
            "module": "Inventory"
        }
        for i in inventory
    ],

    "purchases": [
        {
            "id": p.id,
            "name": p.invoice_no,
            "module": "Purchase"
        }
        for p in purchases
    ],

    "sales_orders": [
        {
            "id": s.id,
            "name": s.sales_order_number,
            "module": "Sales Order"
        }
        for s in sales_orders
    ],

    "shipments": [
        {
            "id": sh.id,
            "name": sh.shipment_number,
            "module": "Shipment"
        }
        for sh in shipments
    ]
}