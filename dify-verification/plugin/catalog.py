"""Fixed-host, bounded access to the public Giky API catalog."""
import json

import requests

CATALOG_URL = "https://gikyapi.com/api/catalog"
MAX_BYTES = 2_000_000
OPERATIONS = ("text-to-image", "image-to-image", "text-to-video", "image-to-video")


def read_catalog():
    try:
        with requests.get(CATALOG_URL, timeout=(4, 10), stream=True, allow_redirects=False) as response:
            if response.status_code != 200:
                raise ValueError(f"Giky API public catalog returned HTTP {response.status_code}.")
            raw = bytearray()
            for chunk in response.iter_content(chunk_size=65536):
                raw.extend(chunk)
                if len(raw) > MAX_BYTES:
                    raise ValueError("Giky API public catalog exceeds the response size limit.")
    except requests.RequestException:
        raise ValueError("Could not reach the Giky API public catalog.") from None
    try:
        catalog = json.loads(raw)
    except (ValueError, UnicodeError):
        raise ValueError("Giky API public catalog did not return valid JSON.") from None
    if not isinstance(catalog, dict) or not isinstance(catalog.get("models"), list) or not isinstance(catalog.get("currency"), str):
        raise ValueError("Giky API public catalog has an unexpected shape.")
    return catalog
