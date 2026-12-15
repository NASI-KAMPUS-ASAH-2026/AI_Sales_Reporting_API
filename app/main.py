from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

from app.sales_reporting import generate_report


app = FastAPI(
    title="Nasi Kampus - AI Sales Reporting API",
    version="1.0.0",
    description="REST API untuk menghasilkan laporan penjualan bulanan dan tahunan.",
)


class SalesRecord(BaseModel):
    model_config = ConfigDict(extra="ignore")

    order_id: str = Field(min_length=1)
    order_date: str
    status: str
    qty: int = Field(default=0, ge=0)
    unit_price: int = Field(default=0, ge=0)


class ReportRequest(BaseModel):
    period_type: Literal["monthly", "yearly"]
    year: int = Field(ge=2000, le=2100)
    month: int | None = Field(default=None, ge=1, le=12)
    records: list[SalesRecord]


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "ai-sales-reporting"}


@app.post("/api/v1/reports")
def create_sales_report(request: ReportRequest):
    if request.period_type == "monthly" and request.month is None:
        raise HTTPException(status_code=422, detail="month wajib diisi untuk laporan bulanan.")

    try:
        records = [record.model_dump() for record in request.records]
        return generate_report(
            records=records,
            period_type=request.period_type,
            year=request.year,
            month=request.month,
        )
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
