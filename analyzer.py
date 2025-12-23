try:
    from zxcvbn import zxcvbn
    ZXCVBN_AVAILABLE = True
except ImportError:
    ZXCVBN_AVAILABLE = False


def analyze_password(password):
    if not password:
        return "Enter a password."

    if ZXCVBN_AVAILABLE:
        result = zxcvbn(password)
        score = result['score']
        crack_time = result['crack_times_display']['offline_fast_hashing_1e10_per_second']
        feedback = result['feedback']['suggestions']

        return (
            f"Score (0-4): {score}\n"
            f"Crack Time: {crack_time}\n"
            f"Suggestions: {', '.join(feedback) if feedback else 'Strong password'}"
        )
    else:
        strength = 0
        if len(password) >= 8:
            strength += 1
        if any(c.isupper() for c in password):
            strength += 1
        if any(c.isdigit() for c in password):
            strength += 1
        if any(c in "!@#$%^&*" for c in password):
            strength += 1

        return f"Basic Strength Score (0-4): {strength}"
