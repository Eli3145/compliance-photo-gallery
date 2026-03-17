from typing import List, Optional
from pydantic import BaseModel

class ImagePair(BaseModel):
    compliance_id: str
    original_url: str
    edited_url: Optional[str] = None

class Property(BaseModel):
    id: int
    address: str
    image_pairs: List[ImagePair] = []
