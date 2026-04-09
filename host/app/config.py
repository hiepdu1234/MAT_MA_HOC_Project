from dataclasses import dataclass
import os


def _as_bool(value: str | None, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    service_name: str = os.getenv("HOST_SERVICE_NAME", "confidential-host")
    port: int = int(os.getenv("HOST_SERVICE_PORT", "8080"))
    enclave_mode: str = os.getenv("ENCLAVE_MODE", "mock")
    require_remote_attestation: bool = _as_bool(
        os.getenv("REQUIRE_REMOTE_ATTESTATION"),
        True,
    )
    log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()


settings = Settings()
