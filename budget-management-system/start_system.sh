#!/bin/bash

# Budget Management System Startup Script
echo "🚀 Starting Budget Management System..."

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to check if port is available
port_available() {
    ! lsof -i:$1 >/dev/null 2>&1
}

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}📋 Checking prerequisites...${NC}"

# Check Python
if ! command_exists python3; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python 3 found${NC}"

# Check Node.js
if ! command_exists node; then
    echo -e "${RED}❌ Node.js is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Node.js found${NC}"

# Check npm
if ! command_exists npm; then
    echo -e "${RED}❌ npm is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✅ npm found${NC}"

# Check if ports are available
if ! port_available 5000; then
    echo -e "${YELLOW}⚠️  Port 5000 is already in use. Please stop the service using it.${NC}"
    exit 1
fi

if ! port_available 3000; then
    echo -e "${YELLOW}⚠️  Port 3000 is already in use. Please stop the service using it.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Ports 3000 and 5000 are available${NC}"

# Start backend
echo -e "\n${BLUE}🔧 Setting up backend...${NC}"
cd backend

# Install Python dependencies
echo -e "${YELLOW}📦 Installing Python dependencies...${NC}"
if command_exists pip3; then
    pip3 install --user -r requirements.txt
else
    echo -e "${RED}❌ pip3 not found${NC}"
    exit 1
fi

# Initialize database
echo -e "${YELLOW}🗄️  Initializing database...${NC}"
python3 init_db.py

# Start Flask server in background
echo -e "${YELLOW}🚀 Starting Flask backend server...${NC}"
python3 app.py &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Check if backend started successfully
if kill -0 $BACKEND_PID 2>/dev/null; then
    echo -e "${GREEN}✅ Backend server started successfully on http://localhost:5000${NC}"
else
    echo -e "${RED}❌ Failed to start backend server${NC}"
    exit 1
fi

# Setup frontend
echo -e "\n${BLUE}🔧 Setting up frontend...${NC}"
cd ../frontend

# Install Node.js dependencies
echo -e "${YELLOW}📦 Installing Node.js dependencies...${NC}"
npm install

# Start React development server
echo -e "${YELLOW}🚀 Starting React frontend server...${NC}"
npm start &
FRONTEND_PID=$!

# Wait for frontend to start
sleep 5

echo -e "\n${GREEN}🎉 Budget Management System is now running!${NC}"
echo -e "${BLUE}📍 Access the application at: http://localhost:3000${NC}"
echo -e "${BLUE}📍 Backend API available at: http://localhost:5000${NC}"

echo -e "\n${YELLOW}👥 Demo Users:${NC}"
echo -e "Admin: admin / admin123"
echo -e "Finance: finance1 / finance123"
echo -e "HOD: hod_it / hod123"
echo -e "User: user_it1 / user123"

echo -e "\n${YELLOW}📝 To stop the system:${NC}"
echo -e "Press Ctrl+C or run: kill $BACKEND_PID $FRONTEND_PID"

# Function to cleanup on exit
cleanup() {
    echo -e "\n${YELLOW}🛑 Stopping servers...${NC}"
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo -e "${GREEN}✅ Servers stopped${NC}"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Keep script running
wait