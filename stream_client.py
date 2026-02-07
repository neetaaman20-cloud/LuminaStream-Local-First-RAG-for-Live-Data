import asyncio
import time

async def mock_data_stream(processor):
    """Simulates a live feed of news or crypto updates"""
    while True:
        # Replace this with an actual API or WebSocket call
        live_data = "Bitcoin hits new high due to institutional interest." 
        print(f"Ingesting: {live_data}")
        
        processor.add_to_index(live_data, {"timestamp": time.time(), "source": "Pulse"})
        await asyncio.sleep(10) # Wait 10 seconds for next update