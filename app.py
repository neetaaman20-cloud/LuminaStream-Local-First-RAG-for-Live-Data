from fastapi import FastAPI
from processor import StreamProcessor
import threading
import asyncio

app = FastAPI()
# Initialize the processor globally
proc = StreamProcessor()

def start_stream():
    from stream_client import mock_data_stream
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(mock_data_stream(proc))

@app.on_event("startup")
def startup_event():
    # Runs the data ingestion in the background
    thread = threading.Thread(target=start_stream, daemon=True)
    thread.start()

@app.get("/ask")
def ask_lumina(q: str):
    # Removing 'async' here prevents the server from hanging
    print(f"Searching for: {q}")
    context = proc.query(q)
    return {"query": q, "context_found": context}