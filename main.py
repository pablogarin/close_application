import hashlib
from io import BytesIO
import pycurl
import json


URL = "https://api.close.com/buildwithus/"


def get_from_api():
    buffer = BytesIO()
    curl = pycurl.Curl()
    curl.setopt(pycurl.URL, URL)
    curl.setopt(pycurl.WRITEDATA, buffer)
    curl.perform()
    curl.close()
    return json.loads(buffer.getvalue().decode("UTF-8"))


def hash_array(key: str, traits: list[str]) -> list[str]:
    result = []
    for trait in traits:
        hash = hashlib.blake2b(key=key.encode("UTF-8"), digest_size=64)
        hash.update(trait.encode("UTF-8"))
        hex_digest = hash.hexdigest()
        result.append(hex_digest.lower())
    return result


if __name__ == "__main__":
    response_data = get_from_api()
    traits = response_data["traits"]
    key = response_data["key"]
    print(json.dumps(hash_array(key, traits)))
