from base64 import b64decode
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


def _validate_b64(value: str, field_name: str) -> str:
    try:
        b64decode(value, validate=True)
    except Exception as exc:
        raise ValueError(f"{field_name} must be valid base64") from exc
    return value


class EncryptedEnvelope(BaseModel):
    algorithm: Literal["AES-256-GCM"] = "AES-256-GCM"
    key_id: str = Field(..., min_length=3, max_length=128)
    iv_b64: str
    encrypted_cek_b64: str
    ciphertext_b64: str
    aad_b64: str | None = None

    @field_validator("iv_b64")
    @classmethod
    def validate_iv(cls, value: str) -> str:
        return _validate_b64(value, "iv_b64")

    @field_validator("encrypted_cek_b64")
    @classmethod
    def validate_cek(cls, value: str) -> str:
        return _validate_b64(value, "encrypted_cek_b64")

    @field_validator("ciphertext_b64")
    @classmethod
    def validate_ciphertext(cls, value: str) -> str:
        return _validate_b64(value, "ciphertext_b64")

    @field_validator("aad_b64")
    @classmethod
    def validate_aad(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return _validate_b64(value, "aad_b64")


class AttestationRequirements(BaseModel):
    require_remote_attestation: bool = True
    expected_tee_platforms: list[str] = Field(
        default_factory=lambda: ["intel-sgx", "amd-sev-snp", "aws-nitro-enclaves"]
    )


class ConfidentialRequest(BaseModel):
    request_id: str = Field(default_factory=lambda: str(uuid4()))
    client_id: str = Field(..., min_length=3, max_length=128)
    operation: str = Field(..., min_length=3, max_length=128)
    envelope: EncryptedEnvelope
    attestation: AttestationRequirements = Field(default_factory=AttestationRequirements)


class ConfidentialResponse(BaseModel):
    request_id: str
    status: Literal["processed"]
    host_service: str
    enclave_mode: str
    attestation_verified: bool
    response_ciphertext_b64: str
    request_digest_hex: str
    warnings: list[str] = Field(default_factory=list)
    processed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class HostInfoResponse(BaseModel):
    service_name: str
    enclave_mode: str
    require_remote_attestation: bool
    supported_operations: list[str]


class HealthResponse(BaseModel):
    status: Literal["healthy"]
    service: str
    enclave_mode: str
