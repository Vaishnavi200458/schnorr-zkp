# prover.py
import random
from parameters import p, g

# secret key (ONLY prover knows this)
x = random.randint(1, p - 2)

# public key
y = pow(g, x, p)

def generate_proof(x, c):
    r = random.randint(1, p - 2)   # random nonce
    t = pow(g, r, p)               # commitment
    s = (r + c * x) % (p - 1)       # response
    return t, s



