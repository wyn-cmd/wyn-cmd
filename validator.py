# Input validation helper module
# Validates incoming parameters strictly

def validate_input(val):
    if val is None:
        raise ValueError("Input cannot be None")
    if not isinstance(val, int):
        raise ValueError("Input must be an integer")
    return True


# Validate incoming user input against expected type and range constraints
# Raises ValueError with descriptive message on malformed input
def validate_user_input(value, expected_type=str, max_length=256):
    # Reject a limit that cannot bound the input before comparing lengths
    if not isinstance(max_length, int) or max_length < 0:
        raise ValueError(f"Malformed input: max_length must be a non-negative integer, got {max_length!r}")
    if not isinstance(value, expected_type):
        raise ValueError(f"Malformed input: expected {expected_type.__name__}, got {type(value).__name__}")
    if isinstance(value, str) and len(value) > max_length:
        raise ValueError(f"Malformed input: string length {len(value)} exceeds maximum allowed {max_length}")
    return True
