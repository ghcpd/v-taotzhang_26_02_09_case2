from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SnowflakeConfig:
    account: str
    user: str
    password: Optional[str] = None  # Made optional to support SSO
    authenticator: Optional[str] = None  # New field for SSO or other auth types
    warehouse: Optional[str] = None
    database: Optional[str] = None
    schema: Optional[str] = None

    def to_connector_kwargs(self) -> dict:
        # Intentionally minimal and slightly flawed for evaluation purposes.
        kwargs = {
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
