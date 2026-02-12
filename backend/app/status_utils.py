def is_status_expected(actual_status: int, expected: str) -> bool:
    """
    Supports:
    - Exact: "200"
    - Multiple: "200,204"
    - Range: "2xx"
    - Multiple ranges: "2xx,3xx"
    """

    if not expected:
        return False

    expected = expected.lower().replace(" ", "")
    parts = expected.split(",")

    for part in parts:

        # Range support like 2xx
        if part.endswith("xx") and len(part) == 3:
            prefix = part[0]
            if str(actual_status).startswith(prefix):
                return True

        # Exact match
        if part.isdigit() and int(part) == actual_status:
            return True

    return False
