from fastapi import FastAPI
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi import _rate_limit_exceeded_handler
from app.core.security_headers import SecurityHeadersMiddleware
from app.core.rate_limiter import limiter

from app.core.config import settings
from app.core.security_exception import SecurityException
from app.core.security_handler import security_exception_handler
from app.core.metrics_middleware import MetricsMiddleware

from app.database.base import Base
from app.database.database import engine

# -------- Import ALL Models --------
from app.models.user_model import User
from app.models.role_model import Role
from app.models.permission_model import Permission
from app.models.role_permission_model import RolePermission
from app.models.user_role_model import UserRole

from app.models.company_model import Company
from app.models.branch_model import Branch
from app.models.department_model import Department
from app.models.team_model import Team
from app.models.employee_model import Employee
from app.models.customer_model import Customer
from app.models.vendor_model import Vendor
from app.models.category_model import Category
from app.models.product_model import Product
from app.models.purchase_model import Purchase
from app.models.purchase_item_model import PurchaseItem
from app.models.sales_model import Sale
from app.models.sale_item_model import SaleItem
from app.models.warehouse_model import Warehouse
from app.models.warehouse_product_model import WarehouseProduct
from app.models.stock_movement_model import StockMovement
from app.models.batch_model import Batch
from app.models.barcode_model import Barcode
from app.models.inventory_reconciliation_model import InventoryReconciliation
from app.models.purchase_request_model import PurchaseRequest
from app.models.purchase_request_item_model import PurchaseRequestItem
from app.models.purchase_quotation_model import PurchaseQuotation
from app.models.purchase_quotation_item_model import PurchaseQuotationItem
from app.models.purchase_order_model import PurchaseOrder
from app.models.purchase_order_item_model import PurchaseOrderItem
from app.models.goods_receipt_model import GoodsReceipt
from app.models.goods_receipt_item_model import GoodsReceiptItem
from app.models.purchase_return_model import PurchaseReturn
from app.models.purchase_return_item_model import PurchaseReturnItem
from app.models.vendor_model import Vendor
from app.models.vendor_payment_model import VendorPayment
from app.models.notification_model import Notification
from app.models.file_upload_model import FileUpload
from app.models.sales_quotation_model import SalesQuotation
from app.models.sales_quotation_item_model import SalesQuotationItem
from app.models.sales_order_item_model import SalesOrderItem
from app.models.sales_order_model import SalesOrder
from app.models.sales_order_item_model import SalesOrderItem
from app.models.shipment_model import Shipment
from app.models.shipment_item_model import ShipmentItem
from app.models.inventory_model import Inventory
from app.models.stock_transaction_model import StockTransaction
from app.models.customer_payment_model import CustomerPayment
from app.models.supplier_payment_model import SupplierPayment
from app.models.expense_model import Expense
from app.models.search_analytics_model import SearchAnalytics
from app.models.audit_log_model import AuditLog

# Create Tables
Base.metadata.create_all(bind=engine)

# -------- Routers --------
from app.api.v1.auth import router as auth_router
from app.api.v1.roles import router as role_router
from app.api.v1.permissions import router as permission_router
from app.api.v1.companies import router as company_router
from app.api.v1.branches import router as branch_router
from app.api.v1.departments import router as department_router
from app.api.v1.teams import router as team_router
from app.api.v1.employees import router as employee_router
from app.api.v1.customers import router as customer_router
from app.api.v1.vendors import router as vendor_router
from app.api.v1.categories import router as category_router
from app.api.v1.products import router as product_router
from app.api.v1.purchases import router as purchase_router
from app.api.v1.sales import router as sales_router
from app.api.v1.warehouses import router as warehouse_router
from app.api.v1.stocks import router as stock_router
from app.api.v1.stock_movements import router as stock_movement_router
from app.api.v1.batches import router as batch_router
from app.api.v1.barcodes import router as barcode_router
from app.api.v1.inventory_reconciliations import router as inventory_reconciliation_router
from app.api.v1.purchase_requests import router as purchase_request_router
from app.api.v1.purchase_quotations import (router as purchase_quotation_router)
from app.api.v1.purchase_orders import router as purchase_order_router
from app.api.v1.goods_receipts import router as goods_receipt_router
from app.api.v1.purchase_returns import router as purchase_return_router
from app.api.v1.vendor_payment import router as vendor_payment_router
from app.api.v1.notification import router as notification_router
from app.api.v1.file_upload import router as file_upload_router
from app.api.v1.dashboard import router as dashboard_router
from app.api.v1.reports import router as reports_router
from app.api.v1.sales_quotation import router as sales_quotation_router
from app.api.v1.sales_order import router as sales_order_router
from app.api.v1.shipments import router as shipment_router
from app.api.v1.shipment_items import (router as shipment_item_router)
from app.api.v1.inventory import router as inventory_router
from app.api.v1.stock_transactions import router as stock_transaction_router
from app.api.v1.customer_payments import (router as customer_payment_router)
from app.api.v1.supplier_payment import (router as supplier_payment_router)
from app.api.v1.expense import router as expense_router
from app.api.v1.search import router as search_router
from app.api.v1.task_queue import router as task_queue_router
from app.api.v1.scheduler import router as scheduler_router
from app.api.v1.integration import router as integration_router
from app.api.v1.webhook import router as webhook_router
from app.api.v1.audit import router as audit_router
from app.api.v1.metrics import router as metrics_router
from app.api.v1.health import router as health_router

from app.api.v2.router import router as v2_router

app = FastAPI(
    title="Enterprise ERP API",
    description="""
Enterprise ERP Backend APIs

Modules Included:

- Authentication
- Users & Roles
- Companies
- Employees
- Customers
- Vendors
- Products
- Inventory
- Purchase Management
- Sales Management
- Finance
- Reports
- Search
- Background Processing
- Integrations
""",
    version="1.0.0",
    contact={
        "name": "Enterprise ERP Team",
        "email": "support@erp.com"
    },
    license_info={
        "name": "STACKLY"
    }
)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    SlowAPIMiddleware
)

app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(MetricsMiddleware)
app.add_exception_handler(
    SecurityException,
    security_exception_handler
)

app.include_router(auth_router)
app.include_router(role_router)
app.include_router(permission_router)
app.include_router(company_router)
app.include_router(branch_router)
app.include_router(department_router)
app.include_router(team_router)
app.include_router(employee_router)
app.include_router(customer_router)
app.include_router(vendor_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(purchase_router)
app.include_router(sales_router)
app.include_router(warehouse_router)
app.include_router(stock_router)
app.include_router(stock_movement_router)
app.include_router(batch_router)
app.include_router(barcode_router)
app.include_router(inventory_reconciliation_router)
app.include_router(purchase_request_router)
app.include_router(purchase_quotation_router)
app.include_router(purchase_order_router)
app.include_router(goods_receipt_router)
app.include_router(purchase_return_router)
app.include_router(vendor_payment_router)
app.include_router(notification_router)
app.include_router(file_upload_router)
app.include_router(dashboard_router)
app.include_router(reports_router)
app.include_router(sales_quotation_router)
app.include_router(sales_order_router)
app.include_router(shipment_router)
app.include_router(shipment_item_router)
app.include_router(inventory_router)
app.include_router(stock_transaction_router)
app.include_router(customer_payment_router)
app.include_router(supplier_payment_router)
app.include_router(expense_router)
app.include_router(search_router)
app.include_router(task_queue_router)
app.include_router(scheduler_router)
app.include_router(integration_router)
app.include_router(webhook_router)
app.include_router(audit_router)
app.include_router(metrics_router)
app.include_router(health_router)

app.include_router(
    v2_router,
    prefix="/api/v2",
    tags=["API Version 2"]
)


@app.get("/", tags=["Health"])
def health():
    return {"message": "Enterprise ERP Running"}