#!/bin/bash
echo "Running database migrations..."
python -m alembic upgrade head
