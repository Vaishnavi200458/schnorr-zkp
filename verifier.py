# verifier.py
import hashlib
from parameters import p, g

def generate_challenge(g, y, t, p):
    data = f"{g}{y}{t}".encode()
    hash_hex = hashlib.sha256(data).hexdigest()
    c = int(hash_hex, 16) % p
    return c

def verify_proof(t, s, y):
    # verifier generates challenge
    c = generate_challenge(g, y, t, p)

    lhs = pow(g, s, p)
    rhs = (t * pow(y, c, p)) % p

    return lhs == rhs, c
