from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import attractions, routes, auth

app = FastAPI(title="Niche Travel API", version="1.0.0")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to Niche Travel API"}

# 注册路由 (稍后实现这些模块)
# app.include_router(attractions.router, prefix="/api/attractions", tags=["attractions"])
# app.include_router(routes.router, prefix="/api/routes", tags=["routes"])
# app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
