from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# import uvicorn

# класс приложения
class DataService:
    def __init__(self):
        self.data = [1,1,2,3,5,8,13]

    def get_item(self, index: int) -> str:
        if index >= len(self.data):
            f_n = int(self.fibonachi(index))
        else:
            f_n = self.data[index]

        return f"Fibonachi[{index}] = {f_n}"

    def get_status(self) -> dict:
        return {"status": "running", "data_count": len(self.data)}

    def fibonachi(self, n):
        sqrt5 = 5**0.5
        f = ((1+sqrt5)/2.0)**n - ((1-sqrt5)/2.0)**n
        return f/sqrt5

# Создаём экземпляр класса
service = DataService()

# Создаём приложение FastAPI
app = FastAPI()

# Модель для запроса
class ItemRequest(BaseModel):
    item: str

# Эндпоинты
@app.post("/process/")
async def process_item_endpoint(request: ItemRequest):
    if request.item.isdigit() and int(request.item) >= 0:
        result = service.get_item(int(request.item))
        return {"result": result}
    else:
        raise HTTPException(
            status_code=400,
            detail="Item ID must be a non-negative integer."
            )

@app.get("/status/")
async def get_status():
    status = service.get_status()
    return status

# Запуск сервера с явным указанием хоста и порта
# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=8001)