from pydantic import BaseModel

class PredictionRequest(BaseModel):
    item_id: int
    on_hand: float
    lead_time: int