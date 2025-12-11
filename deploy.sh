#!/bin/bash
# Deployment script for ClassificationComparator

set -e  # Exit on error

echo "=== ClassificationComparator Deployment Script ==="
echo ""

# Configuration
APP_NAME="classification-comparator"
DEPLOY_ENV="${DEPLOY_ENV:-production}"
DOCKER_COMPOSE_FILE="${DOCKER_COMPOSE_FILE:-docker-compose.yml}"

echo "Environment: $DEPLOY_ENV"
echo "Docker Compose File: $DOCKER_COMPOSE_FILE"
echo ""

# Function to check prerequisites
check_prerequisites() {
    echo "Checking prerequisites..."

    if ! command -v docker &> /dev/null; then
        echo "Error: Docker is not installed"
        exit 1
    fi

    if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
        echo "Error: Docker Compose is not installed"
        exit 1
    fi

    echo "✓ Prerequisites OK"
    echo ""
}

# Function to build the application
build_app() {
    echo "Building application..."

    if docker compose version &> /dev/null; then
        docker compose build --no-cache
    else
        docker-compose build --no-cache
    fi

    echo "✓ Build complete"
    echo ""
}

# Function to run tests
run_tests() {
    echo "Running tests..."

    # Run tests in a temporary container
    if docker compose version &> /dev/null; then
        docker compose run --rm web pytest tests/ -v
    else
        docker-compose run --rm web pytest tests/ -v
    fi

    echo "✓ Tests passed"
    echo ""
}

# Function to deploy the application
deploy_app() {
    echo "Deploying application..."

    # Stop existing containers
    if docker compose version &> /dev/null; then
        docker compose down
    else
        docker-compose down
    fi

    # Start new containers
    if docker compose version &> /dev/null; then
        docker compose up -d
    else
        docker-compose up -d
    fi

    echo "✓ Deployment complete"
    echo ""
}

# Function to check health
check_health() {
    echo "Checking application health..."

    sleep 5  # Wait for application to start

    max_attempts=30
    attempt=0

    while [ $attempt -lt $max_attempts ]; do
        if curl -f http://localhost:8501/_stcore/health &> /dev/null; then
            echo "✓ Application is healthy"
            return 0
        fi

        attempt=$((attempt + 1))
        echo "Waiting for application to be ready... ($attempt/$max_attempts)"
        sleep 2
    done

    echo "✗ Application health check failed"
    return 1
}

# Function to show logs
show_logs() {
    echo "Recent logs:"
    if docker compose version &> /dev/null; then
        docker compose logs --tail=50 web
    else
        docker-compose logs --tail=50 web
    fi
}

# Function to rollback
rollback() {
    echo "Rolling back deployment..."

    if docker compose version &> /dev/null; then
        docker compose down
    else
        docker-compose down
    fi

    echo "Rollback complete. Please deploy the previous version manually."
}

# Main deployment flow
main() {
    check_prerequisites

    if [ "$1" == "--skip-build" ]; then
        echo "Skipping build step..."
    else
        build_app
    fi

    if [ "$1" == "--skip-tests" ]; then
        echo "Skipping tests..."
    else
        if [ "$DEPLOY_ENV" != "production" ]; then
            run_tests || {
                echo "Tests failed. Aborting deployment."
                exit 1
            }
        fi
    fi

    deploy_app

    if check_health; then
        echo ""
        echo "=========================================="
        echo "✓ Deployment successful!"
        echo "Application is running at: http://localhost:8501"
        echo "=========================================="
        echo ""
        echo "To view logs: docker compose logs -f web"
        echo "To stop: docker compose down"
    else
        echo ""
        echo "=========================================="
        echo "✗ Deployment failed - health check did not pass"
        echo "=========================================="
        show_logs
        rollback
        exit 1
    fi
}

# Run main function
main "$@"
