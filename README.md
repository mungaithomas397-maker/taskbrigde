# TASKBRIDGE

TASKBRIDGE is a digital services platform connecting customers with reliable solutions.

## NOVA

NOVA is the intelligent virtual assistant of TASKBRIDGE.

## Installation

Install dependencies:

    python -m pip install -r requirements.txt

For development:

    python -m pip install -r requirements-dev.txt

## Start backend

    uvicorn nova.backend.api:app --reload

## Run tests

    python -m pytest -v

## Current features

- FastAPI backend
- NOVA knowledge base
- Conversational responses
- In-process conversation memory
- API endpoints
- Automated tests
