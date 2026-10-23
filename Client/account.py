
import sys
import secrets
sys.path.append('/BlockChain_Project')

from Backend.util.util import hash160
from Backend.util.util import Hash256
from Backend.core.EllepticCurve.EllepticCurve import Sha256Point
from Backend.core.DB.DB import AccountDB

class account:
    def createKeys(self):
        Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
        Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

        G = Sha256Point(Gx,Gy)

        self.privatekey = secrets.randbits(256)
        unCompPublicKey = self.privatekey * G     #To get Gx and Gy
        Xpoint  = unCompPublicKey.x
        Ypoint = unCompPublicKey.y

        if Ypoint.num % 2 == 0:
            compressKey = b'\x02' + Xpoint.num.to_bytes(32, 'big')
        else:
            compressKey = b'\x03' + Xpoint.num.to_bytes(32, 'big')

        Hash160 = hash160(compressKey)
        main_pref = b'\x00'

        final_address = main_pref + Hash160

        checkSum = Hash256(final_address)[:4]
        final_address = final_address + checkSum

        BASE58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
        count = 0

        for c in final_address:
            if c == 0:
                count += 1
            else:
                break


        num = int.from_bytes(final_address, 'big')
        pref = '1' * count

        result  = ''

        while num > 0:
            num, mod = divmod(num, 58)
            result = BASE58_ALPHABET[mod] + result

        self.Public_Address = pref + result
        print(self.privatekey)
        print(self.Public_Address)

if __name__ == '__main__':
    acc = account()
    acc.createKeys()
    AccountDB().write([acc.__dict__])