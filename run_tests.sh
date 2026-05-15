#!/bin/bash
cd /home/ubuntu/Antigravity/movie-collection-system

for service in movie-service user-service auth-service collection-service review-service search-service notification-service; do
    echo "=================================="
    echo "Running tests in $service"
    echo "=================================="
    cd $service
    python3 -m pytest test/ -v
    cd ..
done
