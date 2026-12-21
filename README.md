# idempotent-payment-api
A FastAPI-based idempotent payment API that prevents duplicate payments using unique idempotency keys, database transactions, and concurrency-safe request handling.
# Idempotent Payment API

## Overview
A Python FastAPI project that prevents duplicate payment processing.

## Technologies Used
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pytest

## Features
- Payment API
- Unique idempotency key
- Duplicate payment prevention
- Previous response retrieval
- Concurrent request handling

## API Endpoint
POST /payments

## Installation
pip install -r requirements.txt

## Run Application
uvicorn app.main:app --reload

## API Documentation
http://127.0.0.1:8000/docs

## Run Tests
pytest -v
