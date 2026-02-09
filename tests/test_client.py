import pytest
from mini_snowflake_client.client import SnowflakeClient
from mini_snowflake_client.config import SnowflakeConfig


class TestSnowflakeClient:
    def test_password_auth_works(self):
        """Test that password-based authentication still works."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password"
        )
        client = SnowflakeClient(config)
        connection = client.open()
        assert connection.kwargs["account"] == "test_account"
        assert connection.kwargs["user"] == "test_user"
        assert connection.kwargs["password"] == "test_password"
        assert "authenticator" not in connection.kwargs

    def test_sso_externalbrowser_works_without_password(self):
        """Test that SSO with externalbrowser works without password."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config)
        connection = client.open()
        assert connection.kwargs["account"] == "test_account"
        assert connection.kwargs["user"] == "test_user"
        assert connection.kwargs["authenticator"] == "externalbrowser"
        assert "password" not in connection.kwargs

    def test_sso_externalbrowser_with_password_works(self):
        """Test that SSO with externalbrowser works even with password provided."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password",
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config)
        connection = client.open()
        assert connection.kwargs["account"] == "test_account"
        assert connection.kwargs["user"] == "test_user"
        assert connection.kwargs["password"] == "test_password"
        assert connection.kwargs["authenticator"] == "externalbrowser"

    def test_missing_password_and_authenticator_raises_valueerror(self):
        """Test that missing both password and authenticator raises ValueError."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user"
        )
        client = SnowflakeClient(config)
        with pytest.raises(ValueError, match="password is required when no authenticator is specified"):
            client.open()

    def test_empty_authenticator_raises_valueerror(self):
        """Test that empty authenticator raises ValueError."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password",
            authenticator=""
        )
        client = SnowflakeClient(config)
        with pytest.raises(ValueError, match="authenticator cannot be empty or whitespace"):
            client.open()

    def test_whitespace_authenticator_raises_valueerror(self):
        """Test that whitespace-only authenticator raises ValueError."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password",
            authenticator="   "
        )
        client = SnowflakeClient(config)
        with pytest.raises(ValueError, match="authenticator cannot be empty or whitespace"):
            client.open()

    def test_other_authenticator_requires_password(self):
        """Test that other authenticators still require password."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            authenticator="oauth"
        )
        client = SnowflakeClient(config)
        with pytest.raises(ValueError, match="password is required when using authenticator other than 'externalbrowser'"):
            client.open()

    def test_authenticator_passed_through(self):
        """Test that authenticator is passed to the connector."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password",
            authenticator="snowflake"
        )
        client = SnowflakeClient(config)
        connection = client.open()
        assert connection.kwargs["authenticator"] == "snowflake"

    def test_backward_compatibility_password_only(self):
        """Test that existing code with password still works."""
        config = SnowflakeConfig(
            account="test_account",
            user="test_user",
            password="test_password"
        )
        client = SnowflakeClient(config)
        connection = client.open()
        # Should not crash, and password should be passed
        assert connection.kwargs["password"] == "test_password"