from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from mini_snowflake_client.config import SnowflakeConfig
from snowflake.connector import connect


@dataclass
class SnowflakeClient:
    config: SnowflakeConfig

    def open(self) -> Any:
        self.config.validate()
        # Now supports SSO with authenticator and optional password
        return connect(**self.config.to_connector_kwargs())
