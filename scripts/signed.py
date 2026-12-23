"""signed.py - the idea behind an expiring download address."""
import hashlib
import hmac

def sign(path, expires, key):
    mac = hmac.new(key, f"{path}:{expires}".encode(), hashlib.sha256)
    return mac.hexdigest()

def valid(path, expires, signature, key, now):
    return now < expires and hmac.compare_digest(sign(path, expires, key), signature)

if __name__ == "__main__":
    k = b"example-only-key"
    s = sign("photos/1.jpg", 2000, k)
    print(valid("photos/1.jpg", 2000, s, k, 1000), valid("photos/1.jpg", 2000, s, k, 3000))
