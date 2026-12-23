"""webhook.py - verify a signed request and refuse old or repeated ones."""
import hashlib
import hmac

SEEN = set()

def accept(body, stamp, signature, secret, now, window=300):
    if abs(now - stamp) > window:
        return False
    good = hmac.new(secret, f"{stamp}.".encode() + body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(good, signature) or signature in SEEN:
        return False
    SEEN.add(signature)
    return True

if __name__ == "__main__":
    k = b"example-only"
    sig = hmac.new(k, b"100.hello", hashlib.sha256).hexdigest()
    print(accept(b"hello", 100, sig, k, 120), accept(b"hello", 100, sig, k, 130))
