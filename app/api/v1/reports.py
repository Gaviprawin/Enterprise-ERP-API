from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.report_service import service
from app.schemas.report_schema import ReportResponse
from app.schemas.report_schema import ScheduledReportResponse

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# ======================================================
# Employee Excel Report
# ======================================================

@router.get("/employees/excel")
def employee_excel(
    db: Session = Depends(get_db)
):

    file_path = service.employee_excel(db)

    return FileResponse(
        path=file_path,
        filename="employees.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ======================================================
# Employee PDF Report
# ======================================================

@router.get("/employees/pdf")
def employee_pdf(
    db: Session = Depends(get_db)
):

    file_path = service.employee_pdf(db)

    return FileResponse(
        path=file_path,
        filename="employees.pdf",
        media_type="application/pdf"
    )

# ======================================================
# Customer Excel
# ======================================================

@router.get("/customers/excel")
def customer_excel(
    db: Session = Depends(get_db)
):

    file_path = service.customer_excel(db)

    return FileResponse(
        path=file_path,
        filename="customers.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ======================================================
# Customer PDF
# ======================================================

@router.get("/customers/pdf")
def customer_pdf(
    db: Session = Depends(get_db)
):

    file_path = service.customer_pdf(db)

    return FileResponse(
        path=file_path,
        filename="customers.pdf",
        media_type="application/pdf"
    )

# ======================================================
# Vendor Excel
# ======================================================

@router.get("/vendors/excel")
def vendor_excel(
    db: Session = Depends(get_db)
):

    file_path = service.vendor_excel(db)

    return FileResponse(
        path=file_path,
        filename="vendors.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ======================================================
# Vendor PDF
# ======================================================

@router.get("/vendors/pdf")
def vendor_pdf(
    db: Session = Depends(get_db)
):

    file_path = service.vendor_pdf(db)

    return FileResponse(
        path=file_path,
        filename="vendors.pdf",
        media_type="application/pdf"
    )

# ======================================================
# Product Excel
# ======================================================

@router.get("/products/excel")
def product_excel(
    db: Session = Depends(get_db)
):

    file_path = service.product_excel(db)

    return FileResponse(
        path=file_path,
        filename="products.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ======================================================
# Product PDF
# ======================================================

@router.get("/products/pdf")
def product_pdf(
    db: Session = Depends(get_db)
):

    file_path = service.product_pdf(db)

    return FileResponse(
        path=file_path,
        filename="products.pdf",
        media_type="application/pdf"
    )

# ======================================================
# Purchase Order Excel
# ======================================================

@router.get("/purchase-orders/excel")
def purchase_order_excel(
    db: Session = Depends(get_db)
):

    file_path = service.purchase_order_excel(db)

    return FileResponse(
        path=file_path,
        filename="purchase_orders.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# ======================================================
# Purchase Order PDF
# ======================================================

@router.get("/purchase-orders/pdf")
def purchase_order_pdf(
    db: Session = Depends(get_db)
):

    file_path = service.purchase_order_pdf(db)

    return FileResponse(
        path=file_path,
        filename="purchase_orders.pdf",
        media_type="application/pdf"
    )

@router.get(
    "/",
    response_model=ReportResponse
)
def get_reports(
    db: Session = Depends(get_db)
):
    return service.get_reports(db)

@router.get("/dynamic/{module}")
def dynamic_report(
    module: str,
    db: Session = Depends(get_db)
):

    return service.dynamic_report(
        db=db,
        module=module
    )

@router.post(
    "/schedule/{module}",
    response_model=ScheduledReportResponse
)
def schedule_report(
    module: str
):

    return service.schedule_report(module)