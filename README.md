
🌟 LuminaStream: Local-First RAG for Live Data
LuminaStream is a high-performance, privacy-focused Retrieval-Augmented Generation (RAG) engine. It is built to ingest real-time data streams and provide context-aware answers using a locally-hosted vector database and embedding model, specifically optimized for Apple Silicon (M-series) hardware.

🚀 Key Features
Real-time Ingestion: Uses Python multi-threading to ingest live data streams (mocked or via WebSocket) without blocking the primary API.

Local-First AI Architecture: Leverages ChromaDB and all-MiniLM-L6-v2 locally for 100% data privacy and zero API costs.

Metal-Optimized Performance: Configuration optimized to utilize the Neural Engine and GPU on macOS ARM64 architectures.

Asynchronous API: Built with FastAPI to handle high-concurrency queries with minimal latency.

Self-Healing Process Management: Logic designed to automatically handle background data tasks and port conflicts.

🛠️ Tech Stack
Backend: FastAPI (Python)

Vector Database: ChromaDB (Persistent Local Storage)

Embedding Model: all-MiniLM-L6-v2 (Sentence-Transformers)

Concurrency: Python threading & asyncio

Web Server: Uvicorn

📂 Project Structure
Plaintext
LuminaStream/
├── app.py             # FastAPI entry point & API endpoints
├── processor.py       # Local AI logic & Vector DB management
├── stream_client.py   # Real-time data stream simulator
├── requirements.txt   # Project dependencies
└── lumina_db/         # (Generated) Local persistent vector storage
⚙️ Installation & Setup
Clone the repository:

Bash
git clone https://github.com/neetamaan20-cloud/LuminaStream.git
cd LuminaStream
Create and Activate a Virtual Environment:

Bash
python3 -m venv venv
source venv/bin/activate
Install Dependencies:

Bash
pip install -r requirements.txt
⚡ Running the Project
To start the server and begin real-time ingestion, run the following command. It includes a "kill script" to clear any previous instances on port 8000:

Bash
kill -9 $(lsof -ti:8000) 2>/dev/null
python3 -m uvicorn app:app --reload
Note: Wait for the terminal to display --- Model Loaded & Ready --- before querying. This may take 30-60 seconds on the first run as the model downloads.

🔍 Usage
Query the live data stream using curl from a new terminal window:

Bash
curl "http://127.0.0.1:8000/ask?q=What%20is%20happening%20with%20Bitcoin?"
