from fastapi import FastAPI, UploadFile, File
from fastapi.responses import Response
from rembg import remove

app = FastAPI()

@app.get("/")
def root():
    return {"messege":"Hexo Backgroud Remover API"}

@app.post("/removeBg")
async def remove_Background(file : UploadFile = File(...)
):
    image_bytes = await file.read()
    output = remove(image_bytes)

    return Response(
        content= output,
        media_type="image/png"
    )