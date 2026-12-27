from fastapi import APIRouter, HTTPException
from schemas import Item_Limited, Item_Update

# Empty dictionary to store items
items_list: dict[int, Item_Limited] = {}

# Counter to assign IDs to items
id_counter = 1

router = APIRouter(
    prefix='/items',
    tags=['items']
)

@router.post('/', status_code=201)
def create_item(item: Item_Limited):
    global id_counter
    item.id = id_counter
    id_counter += 1
    items_list[item.id] = item
    return item

@router.get('/{item_id}')
def get_item(item_id: int):
    item = items_list.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.get('/')
def get_items(limit: int = 10):
    return list(items_list.values())[:limit]

@router.patch('/{item_id}')
def update_item_partial(item_id: int, item: Item_Update):
    current_item = items_list.get(item_id)
    if not current_item:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_data = item.model_dump(exclude_unset=True)
    updated_item = current_item.model_copy(update=updated_data)
    updated_item.id = item_id
    items_list[item_id] = updated_item
    return updated_item

@router.delete('/{item_id}')
def delete_item(item_id: int):
    if item_id in items_list:
        return items_list.pop(item_id)
    raise HTTPException(status_code=404, detail="Item not found")