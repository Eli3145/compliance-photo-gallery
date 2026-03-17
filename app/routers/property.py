from fastapi import APIRouter
from app.models.schemas import ImagePair
from uuid import uuid4

router = APIRouter(
    prefix="/properties",
    tags=["properties"],
)

@router.post("/{property_id}/upload-pair")
def upload_image_pair(property_id: int, image_pair: ImagePair):
    # generate a compliance ID and override the input if needed or just use input.
    # We will generate one if the field wasn't strictly provided, but ImagePair requires it.
    # Usually in a POST, the backend generates the ID.  If the input model requires it, 
    # we return what they sent or generate a new one to demonstrate.
    
    compliance_id = image_pair.compliance_id or str(uuid4())
    
    # In a real app we'd save this to a database
    return {
        "message": "Image pair uploaded successfully",
        "property_id": property_id,
        "compliance_id": compliance_id,
        "data": image_pair
    }
