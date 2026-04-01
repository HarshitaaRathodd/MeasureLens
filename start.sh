#!/bin/bash

echo "🚀 Starting Backend..."
cd backend
source venv/bin/activate
uvicorn app.main:app --reload &

echo "🚀 Starting Frontend..."
cd ../frontend
npm run dev