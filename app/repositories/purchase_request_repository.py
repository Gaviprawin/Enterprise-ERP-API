from sqlalchemy.orm import Session

from app.models.purchase_request_model import PurchaseRequest
from app.models.purchase_request_item_model import PurchaseRequestItem
from app.models.product_model import Product


class PurchaseRequestRepository:

    # ---------------------------------
    # Purchase Request
    # ---------------------------------

    def create_request(
        self,
        db: Session,
        request: PurchaseRequest
    ):
        db.add(request)
        db.flush()
        return request

    def create_request_item(
        self,
        db: Session,
        item: PurchaseRequestItem
    ):
        db.add(item)

    # ---------------------------------

    def get_all(
        self,
        db: Session
    ):
        return db.query(
            PurchaseRequest
        ).all()

    # ---------------------------------

    def get_by_id(
        self,
        db: Session,
        request_id: int
    ):
        return (
            db.query(PurchaseRequest)
            .filter(
                PurchaseRequest.id == request_id
            )
            .first()
        )

    # ---------------------------------

    def get_by_number(
        self,
        db: Session,
        request_no: str
    ):
        return (
            db.query(PurchaseRequest)
            .filter(
                PurchaseRequest.request_no == request_no
            )
            .first()
        )

    # ---------------------------------

    def update(
        self,
        db: Session,
        request: PurchaseRequest
    ):
        db.commit()
        db.refresh(request)
        return request

    # ---------------------------------

    def delete(
        self,
        db: Session,
        request: PurchaseRequest
    ):
        db.delete(request)
        db.commit()

    # ---------------------------------
    # Product
    # ---------------------------------

    def get_product(
        self,
        db: Session,
        product_id: int
    ):
        return (
            db.query(Product)
            .filter(
                Product.id == product_id
            )
            .first()
        )


repository = PurchaseRequestRepository()