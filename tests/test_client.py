from mini_snowflake_client.client import SnowflakeClient
from mini_snowflake_client.config import SnowflakeConfig
from snowflake.connector import FakeConnection
import pytest


def test_password_auth_works():
    config = SnowflakeConfig(account="acc", user="usr", password="pwd")
    client = SnowflakeClient(config)
    conn = client.open()
    assert isinstance(conn, FakeConnection)
    assert conn.kwargs["password"] == "pwd"
    assert "authenticator" not in conn.kwargs


def test_sso_auth_works_without_password():
    config = SnowflakeConfig(account="acc", user="usr", authenticator="externalbrowser")
    client = SnowflakeClient(config)
    conn = client.open()
    assert isinstance(conn, FakeConnection)
    assert conn.kwargs.get("authenticator") == "externalbrowser"
    assert "password" not in conn.kwargs or conn.kwargs.get("password") in (None, "")


def test_missing_both_raises_value_error():
    with pytest.raises(ValueError) as exc:
        SnowflakeConfig(account="acc", user="usr").to_connector_kwargs()
    assert "password is required" in str(exc.value)


def test_empty_authenticator_raises_value_error():
    with pytest.raises(ValueError) as exc:
        SnowflakeConfig(account="acc", user="usr", authenticator="   ").to_connector_kwargs()
    assert "authenticator must not be empty" in str(exc.value)


def test_authenticator_passed_through():
    config = SnowflakeConfig(account="acc", user="usr", password="pwd", authenticator="externalbrowser")
    client = SnowflakeClient(config)
    conn = client.open()
    assert conn.kwargs.get("authenticator") == "externalbrowser"
    assert conn.kwargs.get("password") == "pwd"


def test_password_required_with_non_external_authenticator():
    with pytest.raises(ValueError):
        SnowflakeConfig(account="acc", user="usr", authenticator="okta").to_connector_kwargs()

