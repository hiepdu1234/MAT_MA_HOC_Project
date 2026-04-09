import logging

from fastapi import FastAPI

from app.config import settings
from app.enclave_client import MockEnclaveClient
from app.models import (
    ConfidentialRequest,
    ConfidentialResponse,
    HealthResponse,
    HostInfoResponse,
)


logging.basicConfig(level=getattr(logging, settings.log_level, logging.INFO))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Confidential Host Service",
    version="0.1.0",
    description=(
        "Host-side API for encrypted requests. This step validates the request "
        "envelope and forwards it to a mock enclave adapter."
    ),
)

enclave_client = MockEnclaveClient(
    service_name=settings.service_name,
    enclave_mode=settings.enclave_mode,
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
def health() -> HealthResponse:
    return HealthResponse(
        status="healthy",
        service=settings.service_name,
        enclave_mode=settings.enclave_mode,
    )


@app.get("/v1/host/info", response_model=HostInfoResponse, tags=["system"])
def host_info() -> HostInfoResponse:
    return HostInfoResponse(
        service_name=settings.service_name,
        enclave_mode=settings.enclave_mode,
        require_remote_attestation=settings.require_remote_attestation,
        supported_operations=[
            "secure-echo",
            "private-analytics",
            "secure-inference",
        ],
    )


@app.post(
    "/v1/confidential/process",
    response_model=ConfidentialResponse,
    tags=["confidential-api"],
)
def process_confidential_request(
    request: ConfidentialRequest,
) -> ConfidentialResponse:
    logger.info(
        "Received encrypted request %s for operation %s from client %s",
        request.request_id,
        request.operation,
        request.client_id,
    )
    return enclave_client.process(request)
