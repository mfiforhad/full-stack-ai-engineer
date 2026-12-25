def summarize_debug_state(required_keys: list[str], environment: dict[str, str]) -> list[str]:
    return [f"{key}: " + ("present" if environment.get(key) else "missing")
            for key in required_keys]
