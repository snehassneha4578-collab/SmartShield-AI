import ipaddress
from urllib.parse import urlsplit

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "ow.ly",
    "is.gd",
    "buff.ly",
    "cutt.ly"
}


def analyze_url(url: str) -> dict:
    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please provide a non-empty URL.")

    url = url.strip()

    if len(url) > 2048:
        raise ValueError("URL is too long to analyze.")

    normalized_url = url if "://" in url else "https://" + url

    try:
        parsed = urlsplit(normalized_url)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        raise ValueError("The URL format is invalid.")

    if parsed.scheme.lower() not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not hostname or "." not in hostname:
        raise ValueError("Please provide a valid domain or IP-based URL.")

    hostname = hostname.lower().rstrip(".")
    evidence = []
    score = 0

    def add_indicator(name: str, weight: int, explanation: str):
        nonlocal score
        score += weight
        evidence.append({
            "indicator": name,
            "weight": weight,
            "explanation": explanation
        })

    try:
        ipaddress.ip_address(hostname)
        add_indicator(
            "IP-based host",
            30,
            "The URL uses an IP address instead of a conventional domain name."
        )
    except ValueError:
        pass

    if hostname in SHORTENER_DOMAINS:
        add_indicator(
            "URL shortener",
            25,
            "The URL uses a shortening service that hides the final destination."
        )

    if parsed.scheme.lower() == "http":
        add_indicator(
            "Unencrypted HTTP",
            15,
            "The URL uses HTTP rather than encrypted HTTPS."
        )

    if parsed.username is not None or parsed.password is not None:
        add_indicator(
            "Embedded user information",
            25,
            "The URL contains user information before the hostname, which can disguise its destination."
        )

    if "xn--" in hostname:
        add_indicator(
            "Punycode domain",
            25,
            "The hostname contains an internationalized domain encoding that deserves closer inspection."
        )

    if len(hostname.split(".")) >= 5:
        add_indicator(
            "Excessive subdomains",
            15,
            "The hostname contains an unusually large number of subdomain levels."
        )

    if len(url) > 150:
        add_indicator(
            "Unusually long URL",
            10,
            "The URL is unusually long and may be difficult to inspect."
        )

    if url.count("%") >= 3:
        add_indicator(
            "Multiple encoded characters",
            10,
            "The URL contains several percent-encoded characters."
        )

    if port is not None and port not in {80, 443}:
        add_indicator(
            "Unusual port",
            15,
            "The URL uses a non-standard web port."
        )

    score = min(score, 100)

    if score >= 60:
        level = "High"
        recommendation = (
            "Avoid opening this URL. Verify the destination through an "
            "independent official source."
        )
    elif score >= 30:
        level = "Medium"
        recommendation = (
            "Inspect the destination carefully and verify the domain "
            "before visiting."
        )
    else:
        level = "Low"
        recommendation = (
            "No strong structural indicators were detected. This does not "
            "guarantee that the website is safe."
        )

    return {
        "url": normalized_url,
        "risk_score": score,
        "score_type": "Heuristic URL indicator score (not a probability)",
        "risk_level": level,
        "evidence": evidence,
        "recommendation": recommendation,
        "disclaimer": (
            "This structural URL analysis does not visit the website or "
            "verify its reputation. A low score does not establish that "
            "a URL is safe."
        )
    }
