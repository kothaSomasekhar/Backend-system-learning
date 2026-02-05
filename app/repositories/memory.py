_items=[]
def add_item(item:dict)->dict:
    _items.append(item)
    return item
def list_items() -> list:
    return _items
