from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from demo_users import demo_users
from bot import STRATEGIES, start_bot, stop_bot, get_trade_logs
from market import get_market_prices  # ← Updated import
from bot import stop_bot, clear_trade_logs


app = FastAPI()

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class LoginRequest(BaseModel):
    username: str
    password: str

class BotStartRequest(BaseModel):
    username: str
    symbol: str
    strategy: str

# Routes
@app.post("/login")
def login(req: LoginRequest):
    user = next((u for u in demo_users if u["username"] == req.username and u["password"] == req.password), None)
    if not user:
        return {"error": "Invalid credentials"}
    return user

@app.get("/strategies")
def get_strategies():
    return STRATEGIES

@app.get("/market")
def get_market():
    return get_market_prices()

@app.post("/bot/start")
def start_bot_endpoint(req: BotStartRequest):
    user = next(u for u in demo_users if u["username"] == req.username)
    target, stoploss = start_bot(user, req.symbol, req.strategy)
    return {"message": "Bot started", "target": target, "stoploss": stoploss}

@app.post("/bot/stop")
def stop_bot_endpoint(req: BotStartRequest):
    user = next(u for u in demo_users if u["username"] == req.username)
    stop_bot(user)
    return {"message": "Bot stopped"}

@app.get("/trades")
def trade_history():
    return get_trade_logs()

@app.post("/logout")
def logout(req: LoginRequest):
    user = next((u for u in demo_users if u["username"] == req.username), None)
    if user:
        stop_bot(user)
    clear_trade_logs()
    return {"message": "Logged out"}


