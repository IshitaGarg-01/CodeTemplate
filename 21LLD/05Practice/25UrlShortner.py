"""
URL Shortener
=============

Primary Requirements:
- Shorten a long URL into a unique short code.
- Redirect a short code to the original URL.
- Support custom short codes.
- Count URL accesses.

Entities:
- ShortUrlRecord
- UrlShortener


record = {
    "long_url": "https://example.com/very/long/path",
    "short_code": "aB3x",
    "access_count": 0,
}

"""

import string


ALPHABET = string.ascii_letters + string.digits


class ShortUrlRecord:
    def __init__(self, long_url: str, short_code: str):
        self.long_url = long_url
        self.short_code = short_code
        self.access_count = 0


class UrlShortener:
    def __init__(self, base_url: str = "https://short.ly"):
        self.base_url = base_url.rstrip("/")
        self.short_code_to_record = {}
        self.long_url_to_short_code = {}
        self.counter = 100000

    def _encode(self, number: int) -> str:
        base = len(ALPHABET)
        if number == 0:
            return ALPHABET[0]

        chars = []
        while number:
            chars.append(ALPHABET[number % base])
            number //= base
        return "".join(reversed(chars))

    def shorten(self, long_url: str, custom_code: str = None) -> str:
        if not long_url:
            raise ValueError("Long URL cannot be empty")

        if long_url in self.long_url_to_short_code:
            return self.long_url_to_short_code[long_url]

        if custom_code:
            if custom_code in self.short_code_to_record:
                raise ValueError("Custom code already exists")
            code = custom_code
        else:
            code = self._encode(self.counter)
            self.counter += 1

            while code in self.short_code_to_record:
                code = self._encode(self.counter)
                self.counter += 1

        record = ShortUrlRecord(long_url, code)
        self.short_code_to_record[code] = record
        self.long_url_to_short_code[long_url] = code
        return code

    def resolve(self, short_code: str) -> str:
        record = self.short_code_to_record.get(short_code)
        if record is None:
            raise ValueError("Short URL not found")

        record.access_count += 1
        return record.long_url

    def build_short_url(self, short_code: str) -> str:
        return f"{self.base_url}/{short_code}"

    def get_short_code(self, short_url: str) -> str:
        prefix = f"{self.base_url}/"
        if not short_url.startswith(prefix):
            raise ValueError("Short URL does not belong to this service")

        short_code = short_url[len(prefix):]
        if not short_code:
            raise ValueError("Short code is missing")
        return short_code


if __name__ == "__main__":
    shortener = UrlShortener()

    code = shortener.shorten("https://example.com/products/1")
    short_url = shortener.build_short_url(code)

    print("Short code:", code)
    print("Short URL:", short_url)
    print("Resolved:", shortener.resolve(shortener.get_short_code(short_url)))
