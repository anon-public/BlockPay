import sys
sys.path.append('G:\\BlockChain_Project')

from Backend.core.Block import Block
from Backend.core.BlockHeader import BlockHeader
from Backend.util.util import Hash256
from Backend.core.DB.DB import BlockchainDB

import time

Zero_Hash = '0' * 64
VERSION = 1


class Blockchain:
    def __init__(self):
        self.GenesisBlock()

    def write_DB(self, block):
        blockchainDB = BlockchainDB()
        blockchainDB.write(block)



    def fetch_DB(self):
        blockchainDB = BlockchainDB()
        return blockchainDB.lastBlock()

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
        self.write_DB([Block(BlockHg, 1 , Blockheader.__dict__,1, Transaction).__dict__])

    def main(self):
        while True:
            lastBlock = self.fetch_DB()
            BlockHg = lastBlock["hg"] + 1
            prevBlockHash = lastBlock["Blkhead"]["blockHash"]
            self.addblock(BlockHg, prevBlockHash)



if __name__ == '__main__':
    blockchain = Blockchain()
    blockchain.main()
     