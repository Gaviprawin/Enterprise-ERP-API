import os

from openpyxl import Workbook

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Table
from reportlab.platypus import TableStyle

from reportlab.lib import colors

from sqlalchemy.orm import Session

from app.repositories.report_repository import repository


REPORT_FOLDER = "reports"

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


class ReportService:

    # =====================================================
    # EMPLOYEE EXCEL
    # =====================================================

    def employee_excel(
        self,
        db: Session
    ):

        employees = repository.get_all_employees(db)

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Employees"

        sheet.append([
            "ID",
            "Employee Code",
            "First Name",
            "Last Name",
            "Email",
            "Phone",
            "Designation",
            "Salary",
            "Status",
            "Joining Date"
        ])

        for employee in employees:

            sheet.append([

                employee.id,

                employee.employee_code,

                employee.first_name,

                employee.last_name,

                employee.email,

                employee.phone,

                employee.designation,

                float(employee.salary),

                employee.status,

                str(employee.date_of_joining)

            ])

        file_path = os.path.join(
            REPORT_FOLDER,
            "employees.xlsx"
        )

        workbook.save(file_path)

        return file_path

    # =====================================================
    # EMPLOYEE PDF
    # =====================================================

    def employee_pdf(
        self,
        db: Session
    ):

        employees = repository.get_all_employees(db)

        file_path = os.path.join(
            REPORT_FOLDER,
            "employees.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4
        )

        data = [[

            "ID",
            "Code",
            "Name",
            "Email",
            "Phone",
            "Designation",
            "Salary",
            "Status"

        ]]

        for employee in employees:

            data.append([

                employee.id,

                employee.employee_code,

                f"{employee.first_name} {employee.last_name or ''}",

                employee.email,

                employee.phone,

                employee.designation,

                str(employee.salary),

                employee.status

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.grey
                ),

                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.whitesmoke
                ),

                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    1,
                    colors.black
                ),

                (
                    "BACKGROUND",
                    (0, 1),
                    (-1, -1),
                    colors.beige
                ),

                (
                    "ALIGN",
                    (0, 0),
                    (-1, -1),
                    "CENTER"
                )

            ])

        )

        document.build([table])

        return file_path
    
    # =====================================================
# CUSTOMER EXCEL
# =====================================================

    def customer_excel(
    self,
    db: Session
):

        customers = repository.get_all_customers(db)

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Customers"

        sheet.append([
            "ID",
            "Customer Code",
            "Company",
            "Contact Person",
            "Email",
            "Phone",
            "GST Number",
            "City",
            "State",
            "Country",
            "Status"
        ])

        for customer in customers:

            sheet.append([

                customer.id,

                customer.customer_code,

                customer.company_name,

                customer.contact_person,

                customer.email,

                customer.phone,

                customer.gst_number,

                customer.city,

                customer.state,

                customer.country,

                customer.status

            ])

        file_path = os.path.join(
            REPORT_FOLDER,
            "customers.xlsx"
        )

        workbook.save(file_path)

        return file_path


# =====================================================
# CUSTOMER PDF
# =====================================================

    def customer_pdf(
        self,
        db: Session
    ):

        customers = repository.get_all_customers(db)

        file_path = os.path.join(
            REPORT_FOLDER,
            "customers.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4
        )

        data = [[

            "Code",
            "Company",
            "Contact",
            "Email",
            "Phone",
            "City",
            "Status"

        ]]

        for customer in customers:

            data.append([

                customer.customer_code,

                customer.company_name,

                customer.contact_person,

                customer.email,

                customer.phone,

                customer.city,

                customer.status

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0,0), (-1,0), colors.grey),

                ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),

                ("GRID", (0,0), (-1,-1), 1, colors.black),

                ("BACKGROUND", (0,1), (-1,-1), colors.beige),

                ("ALIGN", (0,0), (-1,-1), "CENTER")

            ])

        )

        document.build([table])

        return file_path
    
    # =====================================================
# VENDOR EXCEL
# =====================================================

    def vendor_excel(
        self,
        db: Session
    ):

        vendors = repository.get_all_vendors(db)

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Vendors"

        sheet.append([
            "ID",
            "Company ID",
            "Vendor Name",
            "Contact Person",
            "Email",
            "Phone",
            "GST Number",
            "Address",
            "Active"
        ])

        for vendor in vendors:

            sheet.append([

                vendor.id,

                vendor.company_id,

                vendor.name,

                vendor.contact_person,

                vendor.email,

                vendor.phone,

                vendor.gst_number,

                vendor.address,

                "Yes" if vendor.is_active else "No"

            ])

        file_path = os.path.join(
            REPORT_FOLDER,
            "vendors.xlsx"
        )

        workbook.save(file_path)

        return file_path


    # =====================================================
# VENDOR PDF
# =====================================================

    def vendor_pdf(
        self,
        db: Session
    ):

        vendors = repository.get_all_vendors(db)

        file_path = os.path.join(
            REPORT_FOLDER,
            "vendors.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4
        )

        data = [[
            "ID",
            "Vendor",
            "Contact",
            "Email",
            "Phone",
            "GST",
            "Status"
        ]]

        for vendor in vendors:

            data.append([

                vendor.id,

                vendor.name,

                vendor.contact_person,

                vendor.email,

                vendor.phone,

                vendor.gst_number or "",

                "Active" if vendor.is_active else "Inactive"

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),

                ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),

                ("GRID", (0, 0), (-1, -1), 1, colors.black),

                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

                ("ALIGN", (0, 0), (-1, -1), "CENTER")

            ])

        )

        document.build([table])

        return file_path
    

    # =====================================================
# PRODUCT EXCEL
# =====================================================

    def product_excel(
        self,
        db: Session
    ):

        products = repository.get_all_products(db)

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Products"

        sheet.append([
            "ID",
            "SKU",
            "Product Name",
            "Category ID",
            "Vendor ID",
            "Purchase Price",
            "Selling Price",
            "Stock",
            "Reorder Level",
            "Active"
        ])

        for product in products:

            sheet.append([

                product.id,

                product.sku,

                product.name,

                product.category_id,

                product.vendor_id,

                product.purchase_price,

                product.selling_price,

                product.stock_quantity,

                product.reorder_level,

                "Yes" if product.is_active else "No"

            ])

        file_path = os.path.join(
            REPORT_FOLDER,
            "products.xlsx"
        )

        workbook.save(file_path)

        return file_path
    
    # =====================================================
# PRODUCT PDF
# =====================================================

    def product_pdf(
        self,
        db: Session
    ):

        products = repository.get_all_products(db)

        file_path = os.path.join(
            REPORT_FOLDER,
            "products.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4
        )

        data = [[

            "SKU",
            "Product",
            "Purchase",
            "Selling",
            "Stock",
            "Reorder",
            "Status"

        ]]

        for product in products:

            data.append([

                product.sku,

                product.name,

                product.purchase_price,

                product.selling_price,

                product.stock_quantity,

                product.reorder_level,

                "Active" if product.is_active else "Inactive"

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0,0), (-1,0), colors.grey),

                ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),

                ("GRID", (0,0), (-1,-1), 1, colors.black),

                ("BACKGROUND", (0,1), (-1,-1), colors.beige),

                ("ALIGN", (0,0), (-1,-1), "CENTER")

            ])

        )

        document.build([table])

        return file_path
    
    # =====================================================
# PURCHASE ORDER EXCEL
# =====================================================

    def purchase_order_excel(
        self,
        db: Session
    ):

        purchase_orders = repository.get_all_purchase_orders(db)

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Purchase Orders"

        sheet.append([

            "ID",
            "PO Number",
            "Quotation ID",
            "Vendor ID",
            "Order Date",
            "Expected Delivery",
            "Status",
            "Total Amount",
            "Remarks"

        ])

        for po in purchase_orders:

            sheet.append([

                po.id,

                po.po_number,

                po.quotation_id,

                po.vendor_id,

                str(po.order_date),

                str(po.expected_delivery),

                po.status,

                po.total_amount,

                po.remarks

            ])

        file_path = os.path.join(
            REPORT_FOLDER,
            "purchase_orders.xlsx"
        )

        workbook.save(file_path)

        return file_path
    
    # =====================================================
# PURCHASE ORDER PDF
# =====================================================

    def purchase_order_pdf(
        self,
        db: Session
    ):

        purchase_orders = repository.get_all_purchase_orders(db)

        file_path = os.path.join(
            REPORT_FOLDER,
            "purchase_orders.pdf"
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4
        )

        data = [[

            "PO Number",
            "Vendor",
            "Order Date",
            "Delivery",
            "Status",
            "Amount"

        ]]

        for po in purchase_orders:

            data.append([

                po.po_number,

                po.vendor_id,

                str(po.order_date),

                str(po.expected_delivery),

                po.status,

                po.total_amount

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0,0), (-1,0), colors.grey),

                ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),

                ("GRID", (0,0), (-1,-1), 1, colors.black),

                ("BACKGROUND", (0,1), (-1,-1), colors.beige),

                ("ALIGN", (0,0), (-1,-1), "CENTER")

            ])

        )

        document.build([table])

        return file_path


    def get_reports(
    self,
    db: Session
    ):
        return repository.get_reports(db)
    
    def dynamic_report(
    self,
    db: Session,
    module: str
):

        return repository.dynamic_report(
            db=db,
            module=module
        )
    
    def schedule_report(
    self,
    module: str
    ):

        return repository.schedule_report(module)

service = ReportService()

# service = ReportService()