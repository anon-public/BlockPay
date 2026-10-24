from Backend.util.util import Hash256,little_Endian,Little_to_int


class BlockHeader:
    def __init__(self,version,prevBlockHash,merkleroot,timestamp,bits):
        self.version = version
        self.prevBlockHash = prevBlockHash
        self.merkleroot = merkleroot
        self.timestamp = timestamp
        self.bits = bits
        self.nonce = 0
        self.blockHash = ''

    def mine(self, target):
        self.blockHash = target + 1

        while self.blockHash > target:
                self.blockHash = Little_to_int(Hash256(
                    little_Endian(self.version, 4)
                    + bytes.fromhex(self.prevBlockHash)[::-1]
                    + bytes.fromhex(self.merkleroot)
                    + little_Endian(self.timestamp, 4)
                    + self.bits
                    + little_Endian(self.nonce, 4)
                )
            )
                self.nonce += 1
                print(f" Mining Started {self.nonce}", end='\r')

        self.blockHash = little_Endian(self.blockHash, 32).hex()[::-1]
        self.bits = self.bits.hex()


