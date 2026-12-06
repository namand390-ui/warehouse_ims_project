def read_positive_int(prompt: str) -> int:
    raw = input(prompt).strip()
    try:
        val = int(raw)
        if val <= 0:
            print('[Security Alert] Number must be strictly positive.')
            return None
        return val
    except ValueError:
        print('[Security Alert] Invalid numeric format. Rejected safely.')
        return None