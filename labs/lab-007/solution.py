def safe_config(environ, key):
    value = environ.get(key)
    return (value, None) if value else (None, f"missing configuration: {key}")
