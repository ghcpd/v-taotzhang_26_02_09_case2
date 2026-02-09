# Mini Snowflake Client Wrapper

This project provides a lightweight wrapper around `snowflake.connector.connect()` to simplify connecting to Snowflake. It supports both traditional password-based authentication and browser-based SSO (externalbrowser) authenticators.

## Features

- Connect using a simple dataclass configuration
- Supports password authentication
- Supports SSO using `authenticator="externalbrowser"` with optional password
- Performs input validation with clear error messages

## Usage

### Password Authentication

```python
from mini_snowflake_client.config import SnowflakeConfig
from mini_snowflake_client.client import SnowflakeClient

config = SnowflakeConfig(
    account="my_account",
    user="my_user",
    password="my_password"
)
client = SnowflakeClient(config)
conn = client.open()
```

### SSO Authentication (External Browser)

```python
from mini_snowflake_client.config import SnowflakeConfig
from mini_snowflake_client.client import SnowflakeClient

config = SnowflakeConfig(
    account="my_account",
    user="my_user",
    authenticator="externalbrowser"  # no password needed
)
client = SnowflakeClient(config)
conn = client.open()
```

## Running Tests

To run the automated test suite, use the provided script:

```bash
./run_tests.sh
```

or on Windows PowerShell:

```powershell
./run_tests.ps1
```

This will install dependencies and execute `pytest -q`.
