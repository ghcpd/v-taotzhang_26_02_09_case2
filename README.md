# Snowflake Client Wrapper

This is a thin wrapper around the Snowflake connector that provides support for both password-based and SSO authentication.

## Features

- Password-based authentication (backward compatible)
- SSO authentication with `externalbrowser` authenticator
- Input validation with clear error messages
- No network calls (uses fake connector for testing)

## Usage

### Password Authentication

```python
from mini_snowflake_client import SnowflakeClient, SnowflakeConfig

config = SnowflakeConfig(
    account="your_account",
    user="your_user",
    password="your_password"
)
client = SnowflakeClient(config)
connection = client.open()
```

### SSO Authentication

```python
from mini_snowflake_client import SnowflakeClient, SnowflakeConfig

config = SnowflakeConfig(
    account="your_account",
    user="your_user",
    authenticator="externalbrowser"
)
client = SnowflakeClient(config)
connection = client.open()
```

For SSO, the password is optional. The connector will handle browser-based authentication.

## Running Tests

To run the tests, use the provided scripts:

- On Linux/Mac: `./run_tests.sh`
- On Windows: `.\run_tests.ps1`

These scripts will create a virtual environment, install dependencies, and run the tests.