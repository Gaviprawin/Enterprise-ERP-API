from sqlalchemy.orm import Session

from app.models.sales_quotation_model import SalesQuotation


class SalesQuotationRepository:

    # -----------------------------
    # Create
    # -----------------------------

    def create(
        self,
        db: Session,
        quotation: SalesQuotation
    ):

        db.add(quotation)

        db.commit()

        db.refresh(quotation)

        return quotation

    # -----------------------------
    # Get All
    # -----------------------------

    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(SalesQuotation)
            .all()
        )

    # -----------------------------
    # Get By ID
    # -----------------------------

    def get_by_id(
        self,
        db: Session,
        quotation_id: int
    ):

        return (

            db.query(SalesQuotation)

            .filter(
                SalesQuotation.id == quotation_id
            )

            .first()

        )

    # -----------------------------
    # Get By Quotation Number
    # -----------------------------

    def get_by_quotation_number(
        self,
        db: Session,
        quotation_number: str
    ):

        return (

            db.query(SalesQuotation)

            .filter(
                SalesQuotation.quotation_number == quotation_number
            )

            .first()

        )

    # -----------------------------
    # Update
    # -----------------------------

    def update(
        self,
        db: Session,
        quotation: SalesQuotation
    ):

        db.commit()

        db.refresh(quotation)

        return quotation

    # -----------------------------
    # Delete
    # -----------------------------

    def delete(
        self,
        db: Session,
        quotation: SalesQuotation
    ):

        db.delete(quotation)

        db.commit()


repository = SalesQuotationRepository()