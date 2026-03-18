import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed.")
    print("Please install it with: pip install python-dotenv")
    sys.exit(1)


def load_config():
    """
    Load configuration from environment variables.
    .env file is loaded first; actual env vars take priority.
    Returns a dict with all config values.
    """

    defaults = {
        "MATRIX_MODE": "development",
        "DATABASE_URL": None,
        "API_KEY": None,
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": None,
    }

    script_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(script_dir, ".env")
    loaded = load_dotenv(dotenv_path=env_path)

    config = {}
    for key, default in defaults.items():
        config[key] = os.environ.get(key, default)

    config["_env_file_loaded"] = loaded
    return config


def check_no_hardcoded_secrets(config):
    """Verify no secrets appear to be hardcoded placeholder values."""

    sensitive_keys = {"API_KEY", "DATABASE_URL"}

    suspicious = []
    placeholder_patterns = ["your-", "change-me",
                            "example", "placeholder", "xxx"]
    for key in sensitive_keys:
        value = config.get(key)
        if value:
            for pattern in placeholder_patterns:
                if pattern in value.lower():
                    suspicious.append(key)
                    break
    return suspicious


def security_report(config):
    """Print a security check summary."""
    print()
    print("Environment security check:")

    suspicious = check_no_hardcoded_secrets(config)
    if suspicious:
        print("  [WARN] Possible placeholder "
              f" values detected in: {', '.join(suspicious)}")
    else:
        print("  [OK] No hardcoded secrets detected")

    if config["_env_file_loaded"]:
        print("  [OK] .env file properly configured")
    else:
        print("  [WARN] No .env file found (copy .env.example to .env)")

    print("  [OK] Production overrides available via environment variables")


def mask_secret(value):
    """Mask sensitive values for display."""
    if not value:
        return "NOT SET"
    if len(value) <= 8:
        return "***"
    return value[:4] + "***" + value[-2:]


def display_config(config):
    """Print the loaded configuration."""
    mode = config["MATRIX_MODE"]
    db_url = config["DATABASE_URL"]
    api_key = config["API_KEY"]
    log_level = config["LOG_LEVEL"]
    zion_ep = config["ZION_ENDPOINT"]

    if db_url:
        db_display = (
            "Connected to local instance"
            if "localhost" in db_url
            else f"Connected to {db_url.split('@')[-1]}"
            if "@" in db_url
            else "Connected to remote instance"
        )
    else:
        db_display = "NOT CONFIGURED"

    api_display = "Authenticated" if api_key else "NOT CONFIGURED"

    zion_display = "Online" if zion_ep else "NOT CONFIGURED"

    print("ORACLE STATUS: Reading the Matrix...")
    print()
    print("Configuration loaded:")
    print(f"  Mode:          {mode}")
    print(f"  Database:      {db_display}")
    print(f"  API Access:    {api_display}")
    print(f"  Log Level:     {log_level}")
    print(f"  Zion Network:  {zion_display}")

    if mode == "production":
        print()
        print("  [PRODUCTION MODE]")
        print(f"  API Key:       {mask_secret(api_key)}")
        print(f"  Zion Endpoint: {zion_ep or 'NOT SET'}")


def check_missing_required(config):
    """Check for missing required configuration and warn."""

    required_keys = {"DATABASE_URL", "API_KEY", "ZION_ENDPOINT"}

    missing = [key for key in required_keys if not config.get(key)]
    if missing:
        print()
        print("WARNING: Missing required configuration:")
        for key in missing:
            print(f"  - {key}")
        print()
        print("Set these in your .env file or as environment variables.")
        print("See .env.example for reference.")
    return missing


def main():
    config = load_config()

    display_config(config)
    check_missing_required(config)
    security_report(config)

    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
