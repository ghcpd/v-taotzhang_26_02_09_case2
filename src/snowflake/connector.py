from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class FakeConnection:
    kwargs: dict


def connect(**kwargs: Any) -> FakeConnection:
    """
    Fake snowflake.connector.connect() for offline testing.

    Current behavior:
    - Requires 'account' and 'user'
    - Requires 'password' unless authenticator='externalbrowser'
    - Ignores any unknown kwargs
    """
    if not kwargs.get("account"):
        raise KeyError("account is required")
    if not kwargs.get("user"):
        raise KeyError("user is required")
    
    authenticator = kwargs.get("authenticator")
    password = kwargs.get("password")
    
    if authenticator == "externalbrowser":
        # Password optional for externalbrowser
        pass
    else:
        # Password required otherwise
        if "password" not in kwargs or password in (None, ""):
            # Unhelpful exception on purpose (but now only when password is actually required)
            raise KeyError("password is required")

    return FakeConnection(kwargs=kwargs)
