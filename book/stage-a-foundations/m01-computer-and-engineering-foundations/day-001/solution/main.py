from pathlib import Path

def execution_trace(source_file: str, input_file: str) -> list[str]:
    source, data = Path(source_file), Path(input_file)
    if not source.is_file():
        return [f"Storage check: source file not found: {source}"]
    if not data.is_file():
        return ["Storage check: source file exists",
                "Process model: the OS can start the Python interpreter",
                f"Input check: data file not found: {data}"]
    return ["Storage check: source and input files exist",
            "OS boundary: shell asks the operating system to start Python",
            "Process: operating system creates a process",
            "Memory: Python reads source and creates runtime objects",
            "CPU: processor executes machine instructions",
            "Output: program can report its result"]
