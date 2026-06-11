from fastapi import FastAPI

app = FastAPI()

mylist = []

@app.get('/')
def home():
    return {'Hello': 'Amin'}

@app.post('/items/{new_item}')
def add_item(new_item):
    mylist.append(new_item)
    return {'Output': mylist}


@app.get('/getItems/')
def get_all_items():
    return {'result': mylist}


@app.get('/getitem/{index}')
def get_item_by_index(index):
    index = int(index)
    if index < 0 or index > len(mylist):
        return 'Your Index is invalid'
    else:
        
        return {'result' : mylist[index]}

@app.get('/getlastitem/')
def get_lastitem():
    if len(mylist) == 0:
        return 'List Is Empty'
    else:
        return {'reult': mylist[-1]}

@app.delete('/delete_index/{index}')
def delete_item(index):
    index = int(index)
    if index > len(mylist):
        return 'index not found'
    else:
        result = mylist.pop(index)
        return {'output': f' {result} delete from mylist'}
    
@app.delete('/delete_item/{item}')
def delete_item_by_value(item):
    if item not in mylist:
        return f'{item} Not found'
    else:
        mylist.remove(item)
        return f'{item} deleted from mylist'

@app.put('/update_item/{itemId}')
def update_item(itemId, newItem:int):
    itemId = int(itemId)
    if itemId >= len(mylist):
        return f'{itemId} Not Found'
    else:
        mylist[itemId] = newItem
        return {'new mylist': mylist}