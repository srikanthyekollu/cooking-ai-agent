#!/bin/bash
# Render.com startup script for Cooking AI Agent

echo "Starting Cooking AI Agent on Render..."

# Install dependencies with pre-release flag
pip install agent-framework-azure-ai --pre

# Start the Streamlit app
streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true