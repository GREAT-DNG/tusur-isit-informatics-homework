def diffie_hellman_public(secret, g, p):
    return pow(g, secret, p)

def diffie_hellman_shared(other_public, secret, p):
    return pow(other_public, secret, p)
