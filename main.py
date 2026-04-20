# main.py
from prover import generate_proof, x, y
from verifier import verify_proof
from parameters import p, g

print("----- Schnorr Zero Knowledge Proof -----\n")

# Prover does NOT know c beforehand

# Prover sends commitment first
import random
r = random.randint(1, p - 2)
t = pow(g, r, p)
print(f"Commitment (t): {t}")

# Verifier generates challenge
from verifier import generate_challenge
c = generate_challenge(g, y, t, p)
print(f"Challenge (c): {c}")

# Prover computes response
#s = (r + c * x) % (p - 1)
fake_x = x + 1
s = (r + c * fake_x) % (p - 1)
print(f"Response (s): {s}")

# Verifier verifies proof
lhs = pow(g, s, p)
rhs = (t * pow(y, c, p)) % p

print("\nVerification Result:")
if lhs == rhs:
    print("Proof Accepted")
else:
    print("Proof Rejected")
