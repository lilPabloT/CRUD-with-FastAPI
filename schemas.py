from pydantic import BaseModel, Field
    
#Here is created a model for the items, with validations for each field
class Item_Limited(BaseModel):
    id: int | None = None
    name: str = Field(min_length=3)
    descripcion: str | None = Field(max_length=400, default=None)
    price: float = Field(gt=0) #GREATER THAN 0
    stock: int = Field(ge=0) #REATER THAN OR EQUAL TO 0
    
#Model for updating items, with optional fields and validations
class Item_Update(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    descripcion: str | None = Field(default=None, max_length=400)
    price: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)