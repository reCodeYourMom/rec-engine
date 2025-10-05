# lora_inference/app_lora.py
from fastapi import FastAPI
from routers.lora import router as lora_router

app = FastAPI(title="LoRA Inference Service")
app.include_router(lora_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app_lora:app", host="0.0.0.0", port=8000, log_level="info")
