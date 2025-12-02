from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from chatbot_logic import get_bot_response
from app.app.routes import user, order, product, review

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(product.router)
app.include_router(review.router)
app.include_router(order.router)

@app.post("/chat")
async def chat(request: Request):
    body = await request.json()
    user_message = body.get("message")
    bot_response = get_bot_response(user_message)
    return {"response": bot_response}
