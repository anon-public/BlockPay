import sys
sys.path.append('G:\\BlockChain_Project')

from Backend.core.Block import Block
from Backend.core.BlockHeader import BlockHeader
from Backend.util.util import Hash256

import time
import json

Zero_Hash = '0' * 64
VERSION = 1


class Blockchain:
    def __init__(self):
        self.chain = []
        self.GenesisBlock()



    def GenesisBlock(self):
        BlockHg = 0
        prevBlockHash = Zero_Hash
        self.addblock(BlockHg, prevBlockHash)


    def addblock(self, BlockHg, prevBlockHash):
        timestamp = int(time.time())
        Transaction = f'ABC sent {BlockHg} Bitcoins to DEF'
        merkleroot = Hash256(Transaction.encode()).hex()
        bits = '11011101'
        Blockheader = BlockHeader(VERSION, prevBlockHash, merkleroot, timestamp,bits)
        Blockheader.mine()
        self.chain.append(Block(BlockHg, 1 , Blockheader.__dict__,1, Transaction).__dict__)
        print(json.dumps(self.chain, indent= 4))

    def main(self):
        while True:
            lastBlock = self.chain[::-1]
            BlockHg = lastBlock[0]["hg"] + 1
            prevBlockHash = lastBlock[0]["Blkhead"]["blockHash"]
            self.addblock(BlockHg, prevBlockHash)



if __name__ == '__main__':
    blockchain = Blockchain()
    blockchain.main()
     