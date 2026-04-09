from base64 import b64encode
from hashlib import sha256

from app.models import ConfidentialRequest, ConfidentialResponse


class MockEnclaveClient:
    """Mock adapter used until a real enclave service is integrated."""

    def __init__(self, service_name: str, enclave_mode: str) -> None:
        self.service_name = service_name
        self.enclave_mode = enclave_mode

    def process(self, request: ConfidentialRequest) -> ConfidentialResponse:
        digest = sha256()
        digest.update(request.operation.encode("utf-8"))
        digest.update(request.client_id.encode("utf-8"))
        digest.update(request.envelope.ciphertext_b64.encode("utf-8"))
        digest_hex = digest.hexdigest()

        simulated_ciphertext = b64encode(
            f"mock-enclave-response:{request.request_id}:{digest_hex}".encode("utf-8")
        ).decode("ascii")

        warnings = [
            "Mock enclave mode is enabled.",
            "No real TEE decryption or remote attestation is performed in this step.",
        ]

        return ConfidentialResponse(
            request_id=request.request_id,
            status="processed",
            host_service=self.service_name,
            enclave_mode=self.enclave_mode,
            attestation_verified=False,
            response_ciphertext_b64=simulated_ciphertext,
            request_digest_hex=digest_hex,
            warnings=warnings,
        )
