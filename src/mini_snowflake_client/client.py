from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from mini_snowflake_client.config import SnowflakeConfig
from snowflake.connector import connect


@dataclass
class SnowflakeClient:
    config: SnowflakeConfig

    def open(self) -> Any:
        """
        Open a connection to Snowflake.
        
        Supports both password-based and SSO authentication:
        - Password auth: password provided, authenticator omitted or None
        - SSO auth: authenticator='externalbrowser', password optional
        
        Returns:
            FakeConnection: A connection object from the connector
            
        Raises:
            ValueError: If configuration is invalid (missing auth, empty authenticator, etc.)
        """
        return connect(**self.config.to_connector_kwargs())
