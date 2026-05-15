#  Practical Example of an Async API
from fastapi import FastAPI
import asyncio

app = FastAPI()

async def fetch_user_data(user_id: int):
    # Simulate a long-running operation (e.g., database query)
    await asyncio.sleep(2)  # Simulating delay
    return {"user_id": user_id, "name": "John Doe"}

async def fetch_transaction_history(user_id: int):
    # Simulate another long-running operation
    await asyncio.sleep(3)  # Simulating delay
    return {"user_id": user_id, "transactions": ["txn1", "txn2", "txn3"]}

@app.get("/user/{user_id}")
async def get_user_info(user_id: int):
    # Run both operations concurrently
    user_data = await fetch_user_data(user_id)
    transaction_data = await fetch_transaction_history(user_id)
    
    return {**user_data, **transaction_data}