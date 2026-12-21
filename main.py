import json
import uuid

from fastapi import FastAPI, HTTPException, Header
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy.dialects.sqlite import insert

from app.database import Base, engine, SessionLocal
from app.models import Payment

app = FastAPI(title="Idempotent Payment API")

Base.metadata.create_all(bind=engine)


class PaymentRequest(BaseModel):
    amount: float = Field(gt=0)


@app.post("/payments")
def create_payment(
    request: PaymentRequest,
    idempotency_key: str = Header(alias="Idempotency-Key")
):
    if not idempotency_key.strip():
        raise HTTPException(400, "Idempotency key required")

    payment_id = str(uuid.uuid4())

    response = {
        "payment_id": payment_id,
        "amount": request.amount,
        "status": "success",
        "message": "Payment processed successfully"
    }

    with SessionLocal() as db:
        with db.begin():

            statement = insert(Payment).values(
                idempotency_key=idempotency_key,
                payment_id=payment_id,
                amount=request.amount,
                status="success",
                response_json=json.dumps(response)
            ).on_conflict_do_nothing(
                index_elements=["idempotency_key"]
            )

            result = db.execute(statement)

            if result.rowcount == 0:
                existing = db.get(Payment, idempotency_key)

                if existing.amount != request.amount:
                    raise HTTPException(
                        409,
                        "Idempotency key already used with different amount"
                    )

                response = json.loads(existing.response_json)

                return JSONResponse(
                    status_code=200,
                    content=response
                )

        return JSONResponse(
            status_code=201,
            content=response
        )
