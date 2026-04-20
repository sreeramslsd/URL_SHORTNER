import string

# Characters used for Base62 encoding: a-z, A-Z, 0-9
BASE62_ALPHABET = string.ascii_lowercase + string.ascii_uppercase + string.digits
BASE = len(BASE62_ALPHABET)

class EncodingService:
    @staticmethod
    def encode(num):
        """Encode an integer to a Base62 string."""
        if num == 0:
            return BASE62_ALPHABET[0]
        
        arr = []
        while num:
            num, rem = divmod(num, BASE)
            arr.append(BASE62_ALPHABET[rem])
        arr.reverse()
        return ''.join(arr)

    @staticmethod
    def decode(string):
        """Decode a Base62 string to an integer."""
        num = 0
        for char in string:
            num = num * BASE + BASE62_ALPHABET.index(char)
        return num
