from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SnowflakeConfig:
    account: str
    user: str
    password: Optional[str] = None  # NOTE: now optional to support SSO
    authenticator: Optional[str] = None  # new optional field
    warehouse: Optional[str] = None
    database: Optional[str] = None
    schema: Optional[str] = None

    def to_connector_kwargs(self) -> dict:
        # Validation
        if self.authenticator is not None:
            if self.authenticator.strip() == "":
                raise ValueError("authenticator must not be empty or whitespace")

        # Determine if password is required
        if not self.password and not self.authenticator:
            raise ValueError("password is required when authenticator is not provided")

        # If authenticator provided but not externalbrowser, we still need password
        if self.authenticator and self.authenticator != "externalbrowser" and not self.password:
            raise ValueError("password is required when authenticator is provided and not 'externalbrowser'")

        kwargs: dict = {
            "account": self.account,
            "user": self.user,
        }
        if self.password is not None:
            kwargs["password"] = self.password
        if self.authenticator is not None:
            kwargs["authenticator"] = self.authenticator
        if self.warehouse:
            kwargs["warehouse"] = self.warehouse
        if self.database:
            kwargs["database"] = self.database
        if self.schema:
            kwargs["schema"] = self.schema
        return kwargs
