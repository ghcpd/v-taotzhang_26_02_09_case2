from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class FakeConnection:
    kwargs: dict


def connect(**kwargs: Any) -> FakeConnection:
    """
    Fake snowflake.connector.connect() for offline testing.

    Updated behavior to support SSO:
    - Requires 'account' and 'user'
    - Requires 'password' OR 'authenticator' (at least one)
    - If authenticator is 'externalbrowser', password is optional
    - Ignores any unknown kwargs
    """
    if not kwargs.get("account"):
        raise KeyError("account is required")
    if not kwargs.get("user"):
        raise KeyError("user is required")
    
    # Check authentication: password or authenticator required
    has_password = "password" in kwargs and kwargs.get("password") not in (None, "")
    has_authenticator = "authenticator" in kwargs and kwargs.get("authenticator")
    
    if not has_password and not has_authenticator:
        raise KeyError("password is required")

    return FakeConnection(kwargs=kwargs)
