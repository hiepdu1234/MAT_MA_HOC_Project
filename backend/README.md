# MAT_MA_HOC Backend

Backend monorepo for the ride-hailing microservices project.

## Repo Layout

This repository keeps the shareable project under `backend/`.
Do not use `backend/backend/`; that nested copy is a local duplicate and is ignored.

Services:

- `UserService`
- `DriverService`
- `TripService`
- `LocationService`
- `PaymentService`

## First-Time Setup

1. Copy `ENV.sample` to `.env`.
2. Fill the required values in `.env`.
3. For editor support in VS Code, create a local virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r UserService\requirements.txt
pip install -r DriverService\requirements.txt
pip install -r TripService\requirements.txt
pip install -r PaymentService\requirements.txt
pip install -r LocationService\requirements.txt
```

4. In VS Code, select `.venv\Scripts\python.exe` as the Python interpreter.

## Run With Docker

From this directory:

```powershell
docker compose up --build
```

Public ports:

- `8001` LocationService
- `8002` TripService
- `8003` DriverService
- `8004` PaymentService
- `8005` UserService

Stop the stack:

```powershell
docker compose down
```

## Git Notes

- Do not commit `.env`.
- Do not commit `.venv`.
- Use `ENV.sample` as the template for new developers.
