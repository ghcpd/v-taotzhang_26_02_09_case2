# Snowflake Client Wrapper with SSO Support

A lightweight Python wrapper around `snowflake.connector` that simplifies connection management and supports both password-based and SSO (Single Sign-On) authentication.

## Features

- **Password Authentication**: Traditional username/password connections to Snowflake
- **SSO Authentication**: External browser (SAML/IdP) authentication via `externalbrowser` authenticator
- **Clear Validation**: Helpful error messages instead of cryptic exceptions
- **Backward Compatible**: Existing code using password auth continues to work unchanged
- **Type-Safe**: Leverages Python dataclasses with type hints

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Password Authentication

For traditional Snowflake username/password authentication:

```python
from mini_snowflake_client import SnowflakeClient, SnowflakeConfig

config = SnowflakeConfig(
    account="myaccount",
    user="myuser",
    password="mypassword",
    warehouse="compute_wh",
    database="analytics",
    schema="public"
)

client = SnowflakeClient(config=config)
connection = client.open()
```

### SSO Authentication (External Browser)

For browser-based SSO authentication (SAML, Okta, etc.):

```python
from mini_snowflake_client import SnowflakeClient, SnowflakeConfig

config = SnowflakeConfig(
    account="myaccount",
    user="myuser@company.com",
    authenticator="externalbrowser",
    warehouse="compute_wh",
    database="analytics",
    schema="public"
)

client = SnowflakeClient(config=config)
connection = client.open()
# Browser will open automatically for SSO login
```

### Custom Authenticators

Support for other Snowflake authenticators (e.g., Okta, JWT, etc.):

```python
config = SnowflakeConfig(
    account="myaccount",
    user="myuser",
    authenticator="okta",  # or "jwt", "username_password_mfa", etc.
    warehouse="compute_wh"
)

client = SnowflakeClient(config=config)
connection = client.open()
```

## Configuration Options

`SnowflakeConfig` supports the following parameters:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `account` | str | Yes | Snowflake account identifier (e.g., "xy12345") |
| `user` | str | Yes | Username or email for authentication |
| `password` | str \| None | No* | Password for username/password auth |
| `authenticator` | str \| None | No* | Authentication method (e.g., "externalbrowser") |
| `warehouse` | str \| None | No | Default warehouse for the connection |
| `database` | str \| None | No | Default database for the connection |
| `schema` | str \| None | No | Default schema for the connection |

*Note: Either `password` or `authenticator` must be provided, but not necessarily both.

## Authentication Rules

The wrapper enforces these authentication rules:

1. **At least one authentication method required**: Provide either `password` or `authenticator`
2. **Password auth**: Set `password`, leave `authenticator` as None
3. **SSO auth**: Set `authenticator` (e.g., "externalbrowser"), `password` is optional
4. **Non-empty authenticator**: If `authenticator` is provided, it cannot be empty or whitespace-only

Invalid configurations raise `ValueError` with clear messages:

```python
# ❌ Missing both password and authenticator
config = SnowflakeConfig(account="myaccount", user="myuser")
# Raises: ValueError: Either 'password' or 'authenticator' must be provided...

# ❌ Empty authenticator
config = SnowflakeConfig(account="myaccount", user="myuser", authenticator="")
# Raises: ValueError: 'authenticator' cannot be empty or whitespace...

# ✅ Valid password auth
config = SnowflakeConfig(account="myaccount", user="myuser", password="secret")

# ✅ Valid SSO auth
config = SnowflakeConfig(account="myaccount", user="myuser", authenticator="externalbrowser")
```

## Running Tests

### Quick Start (One Command)

**On Linux/macOS:**
```bash
./run_tests.sh
```

**On Windows:**
```powershell
.\run_tests.ps1
```

### What the Test Runners Do

1. Create/activate a Python virtual environment
2. Install dependencies from `requirements.txt`
3. Run the full pytest suite with verbose output

### Manual Test Execution

If you prefer to run tests manually:

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test class
pytest test_snowflake_integration.py::TestPasswordAuthentication -v

# Run specific test
pytest test_snowflake_integration.py::TestPasswordAuthentication::test_password_auth_basic -v
```

## Test Coverage

The test suite includes 30+ tests organized into 8 test classes:

- **TestPasswordAuthentication**: Backward compatibility for password-based auth
- **TestSSOAuthentication**: SSO with externalbrowser and other authenticators
- **TestValidationErrors**: Input validation and error handling
- **TestPassThroughCorrectness**: Values are correctly forwarded to connector
- **TestRegressionGuard**: Previous "crashy" behavior replaced with clear validation
- **TestBackwardCompatibility**: Existing code patterns still work
- **TestEdgeCases**: Edge cases like empty strings, None values, minimal configs

Run tests with:
```bash
pytest test_snowflake_integration.py -v
```

## Architecture

```
mini_snowflake_client/
├── client.py          # SnowflakeClient class (connection management)
├── config.py          # SnowflakeConfig dataclass (configuration + validation)
└── __init__.py        # Package exports

snowflake/
└── connector.py       # Fake connector for offline testing

test_snowflake_integration.py  # Comprehensive pytest suite
```

## Implementation Details

### Configuration Validation

The `SnowflakeConfig` class performs validation in the `to_connector_kwargs()` method:

1. **Pre-connection validation** ensures credentials are valid before calling the connector
2. **Clear error messages** guide users to the correct authentication method
3. **Validation happens early** preventing cryptic errors from the underlying connector

### Backward Compatibility

- The `SnowflakeClient.open()` public API remains unchanged
- Existing code passing `password` continues to work
- `SnowflakeConfig` is still a frozen dataclass (immutable)

### SSO Support

- `authenticator` field is optional and passed directly to `snowflake.connector.connect()`
- When `authenticator="externalbrowser"`, password is not required
- Custom authenticators (okta, jwt, etc.) are also supported

## Troubleshooting

### "Either 'password' or 'authenticator' must be provided"

You must provide at least one authentication method. Choose one:
- **Password auth**: `password="mypassword"`, no authenticator
- **SSO auth**: `authenticator="externalbrowser"`, no password required

### "'authenticator' cannot be empty or whitespace"

The `authenticator` field must be a non-empty string. Provide a valid value like:
- `"externalbrowser"` for browser-based SSO
- `"okta"` for Okta authentication
- `"jwt"` for JWT token authentication

### Tests fail with import errors

Ensure you're running tests from the workspace root:
```bash
cd /path/to/workspace
./run_tests.sh  # or .\run_tests.ps1 on Windows
```

## License

Internal tool for Snowflake connectivity.
