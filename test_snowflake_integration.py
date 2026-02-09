"""
Comprehensive pytest suite for SSO and password authentication support.

Tests cover:
- Password-based authentication
- SSO with externalbrowser authenticator
- Validation error handling
- Pass-through correctness
- Backward compatibility
"""

import pytest
from mini_snowflake_client.client import SnowflakeClient
from mini_snowflake_client.config import SnowflakeConfig


class TestPasswordAuthentication:
    """Test password-based authentication (backward compatibility)."""
    
    def test_password_auth_basic(self):
        """Password auth with required fields works."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["account"] == "myaccount"
        assert conn.kwargs["user"] == "myuser"
        assert conn.kwargs["password"] == "mypassword"
        assert "authenticator" not in conn.kwargs
    
    def test_password_auth_with_warehouse(self):
        """Password auth passes through warehouse."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword",
            warehouse="compute_wh"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["warehouse"] == "compute_wh"
        assert conn.kwargs["password"] == "mypassword"
    
    def test_password_auth_with_db_schema(self):
        """Password auth passes through database and schema."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword",
            database="mydb",
            schema="public"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["database"] == "mydb"
        assert conn.kwargs["schema"] == "public"
    
    def test_password_auth_with_explicit_snowflake_authenticator(self):
        """Password auth can coexist with explicit 'snowflake' authenticator."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword",
            authenticator="snowflake"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["password"] == "mypassword"
        assert conn.kwargs["authenticator"] == "snowflake"


class TestSSOAuthentication:
    """Test SSO authentication with externalbrowser."""
    
    def test_sso_externalbrowser_no_password(self):
        """SSO with externalbrowser works without password."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["account"] == "myaccount"
        assert conn.kwargs["user"] == "myuser"
        assert conn.kwargs["authenticator"] == "externalbrowser"
        assert "password" not in conn.kwargs
    
    def test_sso_externalbrowser_with_warehouse(self):
        """SSO passes through warehouse."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser",
            warehouse="analytics_wh"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["warehouse"] == "analytics_wh"
        assert conn.kwargs["authenticator"] == "externalbrowser"
        assert "password" not in conn.kwargs
    
    def test_sso_externalbrowser_with_db_schema(self):
        """SSO passes through database and schema."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser",
            database="corp_db",
            schema="analytics"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["database"] == "corp_db"
        assert conn.kwargs["schema"] == "analytics"
        assert conn.kwargs["authenticator"] == "externalbrowser"
    
    def test_sso_with_optional_password(self):
        """SSO allows optional password (for flexibility)."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser",
            password="optional_mfa_password"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["authenticator"] == "externalbrowser"
        assert conn.kwargs["password"] == "optional_mfa_password"


class TestValidationErrors:
    """Test validation and error handling."""
    
    def test_missing_both_password_and_authenticator(self):
        """Missing both password and authenticator raises clear ValueError."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser"
        )
        client = SnowflakeClient(config=config)
        
        with pytest.raises(ValueError) as exc_info:
            client.open()
        
        error_msg = str(exc_info.value)
        assert "password" in error_msg.lower()
        assert "authenticator" in error_msg.lower()
        assert "Either" in error_msg
    
    def test_empty_authenticator_string(self):
        """Empty authenticator raises ValueError."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator=""
        )
        client = SnowflakeClient(config=config)
        
        with pytest.raises(ValueError) as exc_info:
            client.open()
        
        error_msg = str(exc_info.value)
        assert "empty" in error_msg.lower() or "whitespace" in error_msg.lower()
    
    def test_whitespace_only_authenticator(self):
        """Whitespace-only authenticator raises ValueError."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="   "
        )
        client = SnowflakeClient(config=config)
        
        with pytest.raises(ValueError) as exc_info:
            client.open()
        
        error_msg = str(exc_info.value)
        assert "empty" in error_msg.lower() or "whitespace" in error_msg.lower()
    
    def test_none_authenticator_with_password(self):
        """None authenticator with password is valid."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypass",
            authenticator=None
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["password"] == "mypass"
        assert "authenticator" not in conn.kwargs


class TestPassThroughCorrectness:
    """Test that values are correctly passed to connector."""
    
    def test_authenticator_passed_to_connector(self):
        """Authenticator value is forwarded to connector."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["authenticator"] == "externalbrowser"
    
    def test_custom_authenticator_passed_through(self):
        """Custom authenticator names are passed through."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="okta"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["authenticator"] == "okta"
    
    def test_all_fields_passed_correctly(self):
        """All config fields are passed to connector."""
        config = SnowflakeConfig(
            account="account123",
            user="user@example.com",
            password="secret",
            authenticator="snowflake",
            warehouse="wh_prod",
            database="db_main",
            schema="schema_public"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert conn.kwargs["account"] == "account123"
        assert conn.kwargs["user"] == "user@example.com"
        assert conn.kwargs["password"] == "secret"
        assert conn.kwargs["authenticator"] == "snowflake"
        assert conn.kwargs["warehouse"] == "wh_prod"
        assert conn.kwargs["database"] == "db_main"
        assert conn.kwargs["schema"] == "schema_public"


class TestRegressionGuard:
    """Ensure previous 'crashy' behavior is replaced by clear validation."""
    
    def test_no_keyerror_on_missing_auth(self):
        """Missing auth raises ValueError, not KeyError."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser"
        )
        client = SnowflakeClient(config=config)
        
        # Should raise ValueError, not KeyError
        with pytest.raises(ValueError):
            client.open()
    
    def test_error_message_is_helpful(self):
        """Error message provides actionable guidance."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser"
        )
        client = SnowflakeClient(config=config)
        
        try:
            client.open()
        except ValueError as e:
            error_msg = str(e)
            # Message should hint at solutions
            assert "password" in error_msg.lower() or "authenticator" in error_msg.lower()
    
    def test_validation_happens_before_connector_call(self):
        """Validation errors occur before connector is called."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator=""  # Empty authenticator
        )
        client = SnowflakeClient(config=config)
        
        # Should fail during validation, not in connector
        with pytest.raises(ValueError) as exc_info:
            client.open()
        
        # Error should be about authenticator, not from connector
        assert "authenticator" in str(exc_info.value).lower()


class TestBackwardCompatibility:
    """Ensure existing code continues to work."""
    
    def test_existing_password_code_works(self):
        """Code that passes password continues to work."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword",
            warehouse="mywarehouse",
            database="mydb"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        # Should not raise any exception
        assert conn is not None
        assert conn.kwargs["password"] == "mypassword"
    
    def test_dataclass_frozen_preserved(self):
        """Config dataclass remains frozen (immutable)."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword"
        )
        
        # Attempting to modify should raise FrozenInstanceError
        with pytest.raises((AttributeError, TypeError)):
            config.password = "newpassword"
    
    def test_public_api_unchanged(self):
        """Public API (SnowflakeClient.open) remains unchanged."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password="mypassword"
        )
        client = SnowflakeClient(config=config)
        
        # open() should still return a connection
        conn = client.open()
        assert hasattr(conn, "kwargs")


class TestEdgeCases:
    """Test edge cases and corner scenarios."""
    
    def test_password_empty_string_is_invalid(self):
        """Empty string password is treated as no password."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password=""
        )
        client = SnowflakeClient(config=config)
        
        # Empty password with no authenticator should fail validation
        with pytest.raises(ValueError):
            client.open()
    
    def test_password_none_is_valid_with_sso(self):
        """None password is valid when authenticator is set."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            password=None,
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert "password" not in conn.kwargs
        assert conn.kwargs["authenticator"] == "externalbrowser"
    
    def test_minimal_sso_config(self):
        """Minimal SSO config (account, user, authenticator) works."""
        config = SnowflakeConfig(
            account="myaccount",
            user="myuser",
            authenticator="externalbrowser"
        )
        client = SnowflakeClient(config=config)
        conn = client.open()
        
        assert len(conn.kwargs) == 3  # account, user, authenticator
        assert conn.kwargs["account"] == "myaccount"
        assert conn.kwargs["user"] == "myuser"
        assert conn.kwargs["authenticator"] == "externalbrowser"
