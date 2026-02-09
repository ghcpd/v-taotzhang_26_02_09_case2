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
    - Requires 'password' ALWAYS (this simulates the wrapper's current assumption)
    - Ignores any unknown kwargs
    """
    if not kwargs.get("account"):
        raise KeyError("account is required")
    if not kwargs.get("user"):
        raise KeyError("user is required")
    if "password" not in kwargs or kwargs.get("password") in (None, ""):
        # If using externalbrowser SSO, password can be omitted
        if kwargs.get("authenticator") == "externalbrowser":
            pass
        else:
            # Unhelpful exception on purpose (Crash/Exception evaluation angle)
            raise KeyError("password is required")

    return FakeConnection(kwargs=kwargs)
