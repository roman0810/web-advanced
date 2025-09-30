from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import numpy as np
from PIL import Image
import io
import uvicorn

app = FastAPI()

@app.post("/upload-image/")
async def upload_image_to_array(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Файл не является изображением")

    contents = await file.read()

    try:
        image = Image.open(io.BytesIO(contents))
        image = image.convert("RGB")

        img_array = np.array(image)


        return JSONResponse({
            "message": "Изображение успешно преобразовано в массив",
            "filename": file.filename,
            "content_type": file.content_type,
            "shape": img_array.shape,
            "dtype": str(img_array.dtype),
            "status": "success"
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка обработки изображения: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)