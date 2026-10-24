import hashlib
from Crypto.Hash import RIPEMD160
from hashlib import sha256
from math import log

from Backend.core.EllepticCurve.EllepticCurve import BASE58_ALPHABET

def Hash256(s):
    # Double hashing
    return hashlib.sha256(hashlib.sha256(s).digest()).digest()


def hash160(s):
    return RIPEMD160.new(sha256(s).digest()).digest()

def little_Endian(n,len):
    return n.to_bytes(len, 'little')

def bytes_needed(n):
    if n ==0:
        return 1
    return int(log(n,256) ) + 1

def Little_to_int(b):
    return int.from_bytes(b,'little')



def Decode_Base58(s):
    s = str(s).strip()
    num = 0

    for c in s:

        try:
            num *= 58
            num += BASE58_ALPHABET.index(c)
        except ValueError:
            raise ValueError(f"ILLEGAL CHARACTER: '{c}' is not allowed in Base58. Full string passed was: '{s}'")
    combined = num.to_bytes(25, byteorder= 'big')
    checkSum = combined[21:]

    if Hash256(combined[:21])[:4] != checkSum:
        return ValueError(f'Address Not Correct {checkSum} {Hash256(combined[:21][:4])}')
    
    return combined[1:21] 

def encode_varint(i):
    """encodes an integer as a varint"""
    if i < 0xFD:
        return bytes([i])
    elif i < 0x10000:
        return b"\xfd" + Little_to_int(i, 2)
    elif i < 0x100000000:
        return b"\xfe" + Little_to_int(i, 4)
    elif i < 0x10000000000000000:
        return b"\xff" + Little_to_int(i, 8)
    else:
        raise ValueError("integer too large: {}".format(i))

def merkle_parent(hashes):
    if len(hashes) % 2 == 1:
        hashes.append(hashes[-1])

    parent_level = []

    for i in range(0, len(hashes), 2):
        parent = Hash256(hashes[i]+  hashes[i + 1])
        parent_level.append(parent)

    return parent_level

def merkle_root(hashes):
    current_level = hashes
    while len(current_level) > 1:
        current_level = merkle_parent(current_level)

    return current_level[0]

def target_to_bits(target):
    """Turns a target integer back into bits"""
    raw_bytes = target.to_bytes(32, "big")
    raw_bytes = raw_bytes.lstrip(b"\x00")  # <1>
    if raw_bytes[0] > 0x7F:  # <2>
        exponent = len(raw_bytes) + 1
        coefficient = b"\x00" + raw_bytes[:2]
    else:
        exponent = len(raw_bytes)  # <3>
        coefficient = raw_bytes[:3]  # <4>
    new_bits = coefficient[::-1] + bytes([exponent])  # <5>
    return new_bits