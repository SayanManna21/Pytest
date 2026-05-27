#!/bin/bash
# Docker helper script for running tests in containers
# Usage: ./scripts/docker_run.sh [options]

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Default values
COMMAND="${1:-build}"
SERVICE="${2:-tests}"
BROWSER="${3:-chrome}"

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}Docker Test Runner${NC}"
echo -e "${BLUE}================================${NC}"

case "$COMMAND" in
    build)
        echo -e "${YELLOW}Building Docker image...${NC}"
        docker build -t playwright-tests:latest .
        echo -e "${GREEN}✅ Build complete!${NC}"
        ;;
    
    run)
        echo -e "${YELLOW}Running tests in Docker...${NC}"
        docker run --rm \
            -v "$(pwd)/Reports:/app/Reports" \
            -e BROWSER=$BROWSER \
            -e HEADLESS=true \
            playlist-tests:latest
        echo -e "${GREEN}✅ Tests complete!${NC}"
        ;;
    
    compose)
        echo -e "${YELLOW}Running tests with Docker Compose...${NC}"
        docker-compose up --build --abort-on-container-exit || true
        echo -e "${GREEN}✅ Tests complete!${NC}"
        ;;
    
    compose-down)
        echo -e "${YELLOW}Stopping Docker Compose services...${NC}"
        docker-compose down
        echo -e "${GREEN}✅ Services stopped!${NC}"
        ;;
    
    clean)
        echo -e "${YELLOW}Cleaning Docker resources...${NC}"
        docker-compose down
        docker rmi playwright-tests:latest || true
        docker system prune -f
        echo -e "${GREEN}✅ Cleanup complete!${NC}"
        ;;
    
    *)
        echo -e "${RED}Unknown command: $COMMAND${NC}"
        echo "Available commands:"
        echo "  build       - Build Docker image"
        echo "  run         - Run tests in Docker"
        echo "  compose     - Run with Docker Compose"
        echo "  compose-down - Stop Docker Compose"
        echo "  clean       - Clean up Docker resources"
        exit 1
        ;;
esac
