# Mini Snowflake Client

This repository contains a thin wrapper around the Snowflake Python connector, designed for use in environments where you may want to switch between password-based authentication and browser-based SSO (externalbrowser) authentication.

## Features

- Wrapper around `snowflake.connector.connect()` for simplified configuration
- Support for password-based and SSO (`externalbrowser`) authentication
- Input validation with clear error messages
- Fake connector included for offline testing

## Usage

### Password Authentication

```python
from mini_snowflake_client.config import SnowflakeConfig
from mini_snowflake_client.client import SnowflakeClient

cfg = SnowflakeConfig(
    account="your_account",
    user="your_user",
    password="your_password",
)
client = SnowflakeClient(cfg)
conn = client.open()
# Use conn as needed
```

### SSO Authentication (External Browser)

```python
from mini_snowflake_client.config import SnowflakeConfig
from mini_snowflake_client.client import SnowflakeClient

cfg = SnowflakeConfig(
    account="your_account",
    user="your_user",
    authenticator="externalbrowser",
    # password may be omitted
)
client = SnowflakeClient(cfg)
conn = client.open()
# This will open a browser for SSO authentication
```

### Validation

- If both `password` and `authenticator` are missing, a `ValueError` is raised.
- If `authenticator` is provided but empty/whitespace, a `ValueError` is raised.
- If `authenticator` is not `externalbrowser`, a password is required.

## Running Tests

A simple command is provided to create a virtual environment, install dependencies, and run the test suite.

```bash
./run_tests.sh  # on Unix-like systems
./run_tests.ps1 # on Windows PowerShell
```

This will run the pytest suite against the fake Snowflake connector and validate all expected behaviors.
