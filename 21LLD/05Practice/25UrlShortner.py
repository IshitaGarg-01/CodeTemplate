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
"""

import string


ALPHABET = string.ascii_letters + string.digits


class ShortUrlRecord:
    def __init__(self, long_url: str, short_code: str):
        self.long_url = long_url
        self.short_code = short_code
        self.access_count = 0


class UrlShortener:
    def __init__(self):
        self.code_to_record = {}
        self.url_to_code = {}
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

        if long_url in self.url_to_code:
            return self.url_to_code[long_url]

        if custom_code:
            if custom_code in self.code_to_record:
                raise ValueError("Custom code already exists")
            code = custom_code
        else:
            code = self._encode(self.counter)
            self.counter += 1

            while code in self.code_to_record:
                code = self._encode(self.counter)
                self.counter += 1

        record = ShortUrlRecord(long_url, code)
        self.code_to_record[code] = record
        self.url_to_code[long_url] = code
        return code

    def resolve(self, short_code: str) -> str:
        record = self.code_to_record.get(short_code)
        if record is None:
            raise ValueError("Short URL not found")

        record.access_count += 1
        return record.long_url


if __name__ == "__main__":
    shortener = UrlShortener()
    code = shortener.shorten("https://example.com/products/1")
    print(code, shortener.resolve(code))
