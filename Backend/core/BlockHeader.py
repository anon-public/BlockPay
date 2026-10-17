from Backend.util.util import Hash256


class BlockHeader:
    def __init__(self,version,prevBlockHash,merkleroot,timestamp,bits):
        self.version = version
        self.prevBlockHash = prevBlockHash
        self.merkleroot = merkleroot
        self.timestamp = timestamp
        self.bits = bits
        self.nonce = 0
        self.blockHash = ''

    def mine(self):
        while(self.blockHash[0:4]) != '0000':
            self.blockHash = Hash256((str(self.version) + self.prevBlockHash + self.merkleroot + str(self.timestamp) + 
                                      self.bits + str(self.nonce)).encode()).hex()
            self.nonce += 1
        print(f" Mining Started {self.nonce}", end='\r')


