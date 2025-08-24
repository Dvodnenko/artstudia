#!/bin/bash

# Docker management script for Semester Project

set -e

function show_help() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  dev-up      Start development environment"
    echo "  dev-down    Stop development environment"
    echo "  prod-up     Start production environment"
    echo "  prod-down   Stop production environment"
    echo "  build       Build all images"
    echo "  rebuild     Rebuild all images from scratch"
    echo "  logs        Show logs from all services"
    echo "  clean       Remove all containers, networks, and volumes"
    echo "  migrate     Run database migrations"
    echo "  shell-be    Open shell in backend container"
    echo "  shell-fe    Open shell in frontend container"
    echo "  help        Show this help message"
}

function dev_up() {
    echo "🚀 Starting development environment..."
    docker-compose -f docker-compose.dev.yml up -d --build
    echo "✅ Development environment is running!"
    echo "🌐 Frontend: http://localhost:3000"
    echo "⚡ Backend: http://localhost:8000"
    echo "🗄️ PostgreSQL: localhost:5432"
    echo "🔴 Redis: localhost:6379"
}

function dev_down() {
    echo "🛑 Stopping development environment..."
    docker-compose -f docker-compose.dev.yml down
    echo "✅ Development environment stopped!"
}

function prod_up() {
    echo "🚀 Starting production environment..."
    docker-compose up -d --build
    echo "✅ Production environment is running!"
    echo "🌐 Frontend: http://localhost:3000"
    echo "⚡ Backend: http://localhost:8000"
    echo "🗄️ PostgreSQL: localhost:5432"
    echo "🔴 Redis: localhost:6379"
}

function prod_down() {
    echo "🛑 Stopping production environment..."
    docker-compose down
    echo "✅ Production environment stopped!"
}

function build_images() {
    echo "🔨 Building all Docker images..."
    docker-compose build --no-cache
    docker-compose -f docker-compose.dev.yml build --no-cache
    echo "✅ All images built successfully!"
}

function rebuild_images() {
    echo "🔨 Rebuilding all Docker images from scratch..."
    docker-compose build --no-cache --pull
    docker-compose -f docker-compose.dev.yml build --no-cache --pull
    echo "✅ All images rebuilt successfully!"
}

function show_logs() {
    if [ "$2" = "dev" ]; then
        docker-compose -f docker-compose.dev.yml logs -f
    else
        docker-compose logs -f
    fi
}

function clean_all() {
    echo "🧹 Cleaning up Docker resources..."
    echo "⚠️  This will remove all containers, networks, and volumes!"
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        docker-compose down -v --remove-orphans
        docker-compose -f docker-compose.dev.yml down -v --remove-orphans
        docker system prune -f
        echo "✅ Cleanup completed!"
    else
        echo "❌ Cleanup cancelled."
    fi
}

function migrate_db() {
    echo "📋 Running database migrations..."
    if docker-compose ps | grep -q semester_backend; then
        docker-compose exec backend alembic upgrade head
    elif docker-compose -f docker-compose.dev.yml ps | grep -q semester_backend_dev; then
        docker-compose -f docker-compose.dev.yml exec backend alembic upgrade head
    else
        echo "❌ Backend container is not running. Please start the environment first."
        exit 1
    fi
    echo "✅ Migrations completed!"
}

function shell_backend() {
    if docker-compose ps | grep -q semester_backend; then
        docker-compose exec backend bash
    elif docker-compose -f docker-compose.dev.yml ps | grep -q semester_backend_dev; then
        docker-compose -f docker-compose.dev.yml exec backend bash
    else
        echo "❌ Backend container is not running. Please start the environment first."
        exit 1
    fi
}

function shell_frontend() {
    if docker-compose ps | grep -q semester_frontend; then
        docker-compose exec frontend sh
    elif docker-compose -f docker-compose.dev.yml ps | grep -q semester_frontend_dev; then
        docker-compose -f docker-compose.dev.yml exec frontend sh
    else
        echo "❌ Frontend container is not running. Please start the environment first."
        exit 1
    fi
}

case "$1" in
    dev-up)
        dev_up
        ;;
    dev-down)
        dev_down
        ;;
    prod-up)
        prod_up
        ;;
    prod-down)
        prod_down
        ;;
    build)
        build_images
        ;;
    rebuild)
        rebuild_images
        ;;
    logs)
        show_logs $@
        ;;
    clean)
        clean_all
        ;;
    migrate)
        migrate_db
        ;;
    shell-be)
        shell_backend
        ;;
    shell-fe)
        shell_frontend
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo ""
        show_help
        exit 1
        ;;
esac
