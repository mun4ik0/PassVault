import secrets
import string

def generate(
             length : int,
             uppercase : bool,
             lowercase : bool,
             digits : bool,
             special_symbols : bool
             ) -> str:
    pools : tuple[tuple[bool, str], ...] = (
        (uppercase, string.ascii_uppercase),
        (lowercase, string.ascii_lowercase),
        (digits, string.digits),
        (special_symbols, string.punctuation),
    )

    for enabled, chars in pools:
        if enabled:
            break
    else:
        return ""

    symbols = "".join(chars for enabled, chars in pools if enabled)

    return ''.join(secrets.choice(symbols) for _ in range(length))
