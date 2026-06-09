#!/bin/bash

# Start FastAPI backend in the background
echo "Starting FastAPI backend on port 8000..."
uvicorn backend.main:app --host 0.0.0.0 --port 8000 &

# Start Streamlit frontend in the foreground
# If PORT is set (e.g. by Render or Hugging Face), use it. Otherwise default to 8501.
PORT=${PORT:-8501}
echo "Starting Streamlit frontend on port $PORT..."
streamlit run frontend/app.py --server.port $PORT --server.address 0.0.0.0
