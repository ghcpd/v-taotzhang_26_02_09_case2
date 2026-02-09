import pytest

from mini_snowflake_client.config import SnowflakeConfig
from mini_snowflake_client.client import SnowflakeClient
from snowflake.connector import FakeConnection


def test_password_authentication_path():
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
        password="secret",
    )
    client = SnowflakeClient(cfg)
    conn = client.open()

    assert isinstance(conn, FakeConnection)
    assert conn.kwargs.get("password") == "secret"
    # authenticator should not be passed
    assert "authenticator" not in conn.kwargs or conn.kwargs.get("authenticator") is None


def test_sso_externalbrowser_no_password():
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
        authenticator="externalbrowser",
    )
    client = SnowflakeClient(cfg)
    conn = client.open()

    assert isinstance(conn, FakeConnection)
    assert conn.kwargs.get("authenticator") == "externalbrowser"
    # password should be omitted or empty
    assert conn.kwargs.get("password") in (None, "")


def test_sso_with_password():
    # even with externalbrowser, a password may be provided
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
        authenticator="externalbrowser",
        password="secret",
    )
    client = SnowflakeClient(cfg)
    conn = client.open()

    assert isinstance(conn, FakeConnection)
    assert conn.kwargs.get("authenticator") == "externalbrowser"
    assert conn.kwargs.get("password") == "secret"


def test_missing_password_and_authenticator_raises():
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
    )
    client = SnowflakeClient(cfg)
    with pytest.raises(ValueError) as excinfo:
        client.open()

    assert "either password or authenticator must be provided" in str(excinfo.value)


def test_empty_authenticator_raises():
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
        password="secret",
        authenticator="   ",
    )
    client = SnowflakeClient(cfg)
    with pytest.raises(ValueError) as excinfo:
        client.open()

    assert "authenticator must be a non-empty string" in str(excinfo.value)


def test_non_externalbrowser_without_password_raises():
    cfg = SnowflakeConfig(
        account="acct",
        user="user",
        authenticator="other",
    )
    client = SnowflakeClient(cfg)
    with pytest.raises(ValueError) as excinfo:
        client.open()

    assert "password is required when authenticator is not 'externalbrowser'" in str(excinfo.value)
