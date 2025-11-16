#!/usr/bin/env bash
set -e
echo 'Starting backend (uvicorn) on port 8000...'
uvicorn backend.main:app --reload --port 8000
