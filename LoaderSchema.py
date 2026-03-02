from pydantic import BaseModel
from typing import List

class InvoiceHeader(BaseModel):
    PAN: str
    name_of_assessee: str
    financial_year: str
    


class LineItem(BaseModel):
    name_of_deductor: str
    total_amount_credited: float
    total_tax_deducted: float
    


class Invoice(BaseModel):
    header: InvoiceHeader
    line_items: List[LineItem]