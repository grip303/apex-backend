# FILE: main.py
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import random

app = FastAPI()

# SECURITY: Allow Netlify to talk to this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- MOCK DATABASE (Temporary Memory) ---
fake_products_db = []
fake_affiliate_db = [
    {"partner": "NordVPN", "commission": 0.30, "url": "nord.com/ref", "conversion_rate": 0.045, "trend": "High"},
    {"partner": "KetoCycle", "commission": 0.50, "url": "keto.com/buy", "conversion_rate": 0.012, "trend": "Viral"}
]

# --- AI LOGIC ---
@app.get("/")
def read_root():
    return {"status": "System Online", "latency": "12ms"}

@app.get("/dashboard/stats")
def get_stats():
    return {
        "total_profit": 12450.00,
        "active_campaigns": 42,
        "ai_efficiency": 94,
        "next_payout": 3240.00
    }

@app.post("/brand/generate")
def generate_brand(niche: str, vibe: str = "luxury"):
    # Simulates AI creativity
    prefixes = ["Eco", "Aura", "Nova", "Zen", "Vital"]
    suffixes = ["Co", "Labs", "Home", "Supply", "Works"]
    name = f"{random.choice(prefixes)}{random.choice(suffixes)}"
    return {
        "name": name,
        "slogan": f"The {vibe} future of {niche}.",
        "colors": ["#00f2ea", "#1e293b"]
    }

@app.get("/affiliate/optimize")
def optimize():
    return fake_affiliate_db