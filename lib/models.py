from pydantic import BaseModel


class Reservation(BaseModel):
    count: int
    identifier: str
    title: str
    author: str
    medium: str | None
    total_concurrency: int


class ReservationHistory(BaseModel):
    count: int
    identifier: str
    title: str
    author: str
    medium: str | None


class TokenData(BaseModel):
    id: int
    label: str
    token: str
    collection_id: int
    collection_name: str
