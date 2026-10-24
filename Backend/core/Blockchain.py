import sys
sys.path.append('G:\\BlockChain_Project')

from Backend.core.Block import Block
from Backend.core.BlockHeader import BlockHeader
from Backend.util.util import Hash256,merkleroot
from Backend.core.DB.DB import BlockchainDB
from Backend.core.Tx import CoinBaseTx
from Frontend.run import main


import time
from multiprocessing import Process, Manager

Zero_Hash = '0' * 64
VERSION = 1


class Blockchain:
    def __init__(self, utxos, MemPool):
        self.utxos = utxos
        self.MemPool = MemPool

    def write_DB(self, block):
        blockchainDB = BlockchainDB()
        blockchainDB.write(block)

    def store_utxos_incache(self, Transactions):
        self.utxos[Transactions.TXID] = Transactions

    def read_transactions_from_mempool(self):
        self.TXID = []
        self.addTransactionsInBlock = []

        for tx in self.MemPool:
            self.TXID.append(bytes.fromhex(tx))
            self.addTransactionsInBlock.append(self.MemPool[tx])



    def fetch_DB(self):
        blockchainDB = BlockchainDB()
        return blockchainDB.lastBlock()

    def GenesisBlock(self):
        BlockHg = 0
        prevBlockHash = Zero_Hash
        self.addblock(BlockHg, prevBlockHash)

    def convert_to_JSON(self):
        self.TxJson = []

        for tx in self.addTransactionsInBlock:
            self.TxJson.append(tx.to_dict())


    def addblock(self, BlockHg, prevBlockHash):

        self.read_transactions_from_mempool()

        timestamp = int(time.time())
        
        coinbaseins = CoinBaseTx(BlockHg)
        coinBaseTx = coinbaseins.CoinBaseTrasaction()

        self.TXID.insert(0, bytes.fromhex(self.TXID))
        self.addTransactionsInBlock.insert(0, coinBaseTx)


        merkleroot = merkleroot(self.TXID)[::-1].hex()
        bits = 'ffff001f'
        Blockheader = BlockHeader(VERSION, prevBlockHash, merkleroot, timestamp,bits)
        Blockheader.mine()
        self.store_utxos_incache(coinBaseTx)
        self.convert_to_JSON()

        print(f'Block {BlockHg} mined sucessfully with nonce value of {Blockheader.nonce}')
        self.write_DB([Block(BlockHg, 1 , Blockheader.__dict__,1, self.TxJson).__dict__])

    def main(self):
        lastBlock = self.fetch_DB()
        if lastBlock is None:
            self.GenesisBlock()


        while True:
            lastBlock = self.fetch_DB()
            BlockHg = lastBlock["hg"] + 1
            prevBlockHash = lastBlock["Blkhead"]["blockHash"]
            self.addblock(BlockHg, prevBlockHash)



if __name__ == '__main__':
    with Manager() as manager:
        utxos = manager.dict()
        MemPool = manager.dict()
        web = Process(target=main,args=(utxos,MemPool))
        web.start()

        blockchain = Blockchain(utxos,MemPool)
        blockchain.main()

     