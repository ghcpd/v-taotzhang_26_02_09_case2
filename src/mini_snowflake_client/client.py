from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from mini_snowflake_client.config import SnowflakeConfig
from snowflake.connector import connect


@dataclass
class SnowflakeClient:
    config: SnowflakeConfig

    def open(self) -> Any:
        auth = self.config.authenticator
        pwd = self.config.password

        # Validate authenticator if provided
        if auth is not None and not auth.strip():
            raise ValueError("authenticator must be a non-empty string if provided")

        # If both password and authenticator are missing, that's invalid
        if (pwd is None or pwd == "") and auth is None:
            raise ValueError("either password or authenticator must be provided")

        # Determine if using externalbrowser SSO
        using_external_browser = auth is not None and auth.lower() == "externalbrowser"

        if not using_external_browser:
            # For non-SSO, password must be provided and non-empty
            if pwd is None or pwd == "":
                raise ValueError("password is required when authenticator is not 'externalbrowser'")
        return connect(**self.config.to_connector_kwargs())
