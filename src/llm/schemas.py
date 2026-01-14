from pydantic import BaseModel, Field
from typing import List, Optional, Literal

Severity = Literal["Low", "Medium", "High"]
Likelihood = Literal["Low", "Medium", "High"]
Impact = Literal["Positive", "Negative", "Mixed", "Unknown"]

class Metric(BaseModel):
    period: str
    name: str
    value: Optional[float] = None
    unit: Optional[str] = None
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    evidence: Optional[str] = None
    source_chunk_id: Optional[str] = None

class Event(BaseModel):
    period_or_date: Optional[str] = None
    type: str
    description: str
    impact: Impact = "Unknown"
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    evidence: Optional[str] = None
    source_chunk_id: Optional[str] = None

class Risk(BaseModel):
    category: str
    risk: str
    severity: Severity = "Medium"
    likelihood: Likelihood = "Medium"
    mitigation: Optional[str] = None
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    evidence: Optional[str] = None
    source_chunk_id: Optional[str] = None

class ExtractionResult(BaseModel):
    document_id: str
    company: Optional[str] = None
    currency: Optional[str] = None
    periods: List[str] = []
    metrics: List[Metric] = []
    events: List[Event] = []
    risks: List[Risk] = []
