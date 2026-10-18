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
    num = 0

    for c in s:
        num *= 58
        num += BASE58_ALPHABET.index(c)

    combined = num.to_bytes(25, byteorder= 'big')
    checkSum = combined[21:]

    if Hash256(combined[:21])[:4] != checkSum:
        return ValueError(f'Address Not Correct {checkSum} {Hash256(combined[:-4][:4])}')
    
    return combined[1:21] 
