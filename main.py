import uvicorn
from fastapi import  FastAPI
from routers import api_router

app = FastAPI(title='Product Management System')

# to include routers
app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)