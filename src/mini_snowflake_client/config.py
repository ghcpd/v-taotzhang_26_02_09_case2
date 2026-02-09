from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SnowflakeConfig:
    account: str
    user: str
    password: Optional[str] = None  # Now optional for SSO
    authenticator: Optional[str] = None  # New field for SSO
    warehouse: Optional[str] = None
    database: Optional[str] = None
    schema: Optional[str] = None

    def validate(self) -> None:
        """Validate the configuration before connecting."""
        if self.authenticator is not None:
            if not self.authenticator.strip():
                raise ValueError("authenticator cannot be empty or whitespace")
            if self.authenticator == "externalbrowser":
                # Password is optional for externalbrowser
                pass
            else:
                # For other authenticators, password might still be required, but for now, assume password needed if not externalbrowser
                if self.password is None:
                    raise ValueError("password is required when using authenticator other than 'externalbrowser'")
        else:
            # No authenticator, default to password auth
            if self.password is None:
                raise ValueError("password is required when no authenticator is specified")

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
