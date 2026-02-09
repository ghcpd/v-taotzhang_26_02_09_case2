from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class SnowflakeConfig:
    account: str
    user: str
    password: Optional[str] = None
    authenticator: Optional[str] = None
    warehouse: Optional[str] = None
    database: Optional[str] = None
    schema: Optional[str] = None

    def to_connector_kwargs(self) -> dict:
        # Validate before building kwargs
        self._validate()
        
        kwargs = {
            "account": self.account,
            "user": self.user,
        }
        
        # Add password if provided (non-empty string)
        if self.password:
            kwargs["password"] = self.password
        
        # Add authenticator if provided
        if self.authenticator is not None:
            kwargs["authenticator"] = self.authenticator
        
        if self.warehouse:
            kwargs["warehouse"] = self.warehouse
        if self.database:
            kwargs["database"] = self.database
        if self.schema:
            kwargs["schema"] = self.schema
        return kwargs
    
    def _validate(self) -> None:
        """Validate configuration before connecting."""
        # Treat empty string password as no password
        effective_password = self.password if self.password else None
        
        # Check that either password or SSO authenticator is provided
        if effective_password is None and self.authenticator is None:
            raise ValueError(
                "Either 'password' or 'authenticator' must be provided. "
                "For password auth, provide 'password'. "
                "For SSO, set 'authenticator' (e.g., 'externalbrowser')."
            )
        
        # Check that authenticator is not empty/whitespace if provided
        if self.authenticator is not None:
            if not self.authenticator or not self.authenticator.strip():
                raise ValueError(
                    "'authenticator' cannot be empty or whitespace. "
                    "Provide a valid authenticator name (e.g., 'externalbrowser') "
                    "or omit it for password authentication."
                )
