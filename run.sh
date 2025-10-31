#!/bin/bash

# 3D/4D Mandelbrot Explorer Launch Script
# This script manages the application using UV

set -e

echo "================================================"
echo "   3D/4D Mandelbrot Explorer"
echo "================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo -e "${RED}Error: UV is not installed!${NC}"
    echo "Please install UV from: https://github.com/astral-sh/uv"
    echo "Or install via pip: pip3 install uv"
    exit 1
fi

# Parse command line arguments
ACTION=${1:-run}

case $ACTION in
    run|start)
        echo -e "${BLUE}Starting Mandelbrot Explorer...${NC}"
        echo ""
        
        # Sync dependencies
        echo "Syncing dependencies..."
        uv sync
        
        echo ""
        echo -e "${GREEN}✓ Dependencies synced${NC}"
        echo ""
        echo "Starting Flask web server..."
        echo -e "${YELLOW}Open your browser to: http://localhost:5000${NC}"
        echo ""
        echo "Press Ctrl+C to stop the server"
        echo "================================================"
        echo ""
        
        # Run the application
        uv run python app.py
        ;;
        
    install)
        echo -e "${BLUE}Installing dependencies...${NC}"
        uv sync
        echo -e "${GREEN}✓ Installation complete!${NC}"
        ;;
        
    clean)
        echo -e "${YELLOW}Cleaning up...${NC}"
        rm -rf .venv
        rm -rf static/renders/*
        echo -e "${GREEN}✓ Cleanup complete!${NC}"
        ;;
        
    update)
        echo -e "${BLUE}Updating dependencies...${NC}"
        uv sync --upgrade
        echo -e "${GREEN}✓ Update complete!${NC}"
        ;;
        
    test)
        echo -e "${BLUE}Running test render...${NC}"
        uv run python -c "
from mandelbrot_engine import compute_mandelbrot_3d, create_3d_visualization
import matplotlib
matplotlib.use('Agg')

print('Computing 3D Mandelbrot set...')
data = compute_mandelbrot_3d(200, 200, 50, 1.0, 0.0, 0.0)
print('✓ Computation successful')

print('Creating visualization...')
img = create_3d_visualization(data, 'viridis', 45, 30, 50)
print('✓ Visualization created')

print('Test passed!')
"
        echo -e "${GREEN}✓ Test complete!${NC}"
        ;;
        
    help|--help|-h)
        echo "Usage: ./run.sh [COMMAND]"
        echo ""
        echo "Commands:"
        echo "  run, start    - Start the web application (default)"
        echo "  install       - Install dependencies only"
        echo "  clean         - Clean up virtual environment and renders"
        echo "  update        - Update all dependencies"
        echo "  test          - Run a quick test render"
        echo "  help          - Show this help message"
        echo ""
        echo "Examples:"
        echo "  ./run.sh              # Start the application"
        echo "  ./run.sh install      # Install dependencies"
        echo "  ./run.sh test         # Test the rendering engine"
        ;;
        
    *)
        echo -e "${RED}Error: Unknown command '$ACTION'${NC}"
        echo "Run './run.sh help' for usage information"
        exit 1
        ;;
esac
