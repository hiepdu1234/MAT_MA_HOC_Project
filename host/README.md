# Confidential Host Service

This service is the `host/` component for the confidential computing capstone.

## Scope of This Step

The host service does the following:

- exposes an HTTP API for encrypted requests
- validates the envelope metadata
- forwards the request to an enclave adapter
- returns a structured response for the client

At this stage the enclave adapter is a mock implementation. It does not decrypt
payloads and does not perform real remote attestation yet.

## Files

- `app/main.py`: FastAPI entrypoint
- `app/models.py`: request and response schemas
- `app/config.py`: environment-based settings
- `app/enclave_client.py`: mock enclave adapter

## Run With Docker

1. Copy `.env.example` to `.env`.
2. Start the service:

```powershell
docker compose up --build
```

3. Open:

- `http://localhost:8080/health`
- `http://localhost:8080/docs`

## Next Planned Steps

- add `enclave/` with real TEE-facing logic
- add `attestation/` flow and verifier
- add `client/` scripts for envelope encryption
- add `experiments/` for latency and throughput benchmarks
