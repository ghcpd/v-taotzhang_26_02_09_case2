from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from mini_snowflake_client.config import SnowflakeConfig
from snowflake.connector import connect


@dataclass
class SnowflakeClient:
    config: SnowflakeConfig

    def open(self) -> Any:
        # BUG: This always requires password and provides no authenticator support.
        # BUG: Missing password currently crashes from deep inside the connector.
        return connect(**self.config.to_connector_kwargs())
