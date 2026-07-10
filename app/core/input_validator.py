import re


def contains_xss(text: str) -> bool:
    if text is None:
        return False

    pattern = r"<script.*?>.*?</script>|javascript:|onerror=|onload="
    return re.search(pattern, text, re.IGNORECASE) is not None