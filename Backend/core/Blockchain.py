import sys
sys.path.append('G:\\BlockChain_Project')

from Backend.core.Block import Block
from Backend.core.BlockHeader import BlockHeader
from Backend.util.util import Hash256,merkle_root,target_to_bits
from Backend.core.DB.DB import BlockchainDB
from Backend.core.Tx import CoinBaseTx
from Frontend1.run import main


import time
from multiprocessing import Process, Manager

Zero_Hash = '0' * 64
VERSION = 1
INITIAL_TARGET = 0x0000FFFF00000000000000000000000000000000000000000000000000000000

class Blockchain:
    def __init__(self, utxos, MemPool):
        self.utxos = utxos
        self.MemPool = MemPool
        self.current_target = INITIAL_TARGET
        self.bits = target_to_bits(INITIAL_TARGET)

    def write_DB(self, block):
        blockchainDB = BlockchainDB()
        blockchainDB.write(block)

    def store_utxos_incache(self):
        for tx in self.addTransactionsInBlock:
            print(f'Transaction Added: {tx.TXID}')
            self.utxos[tx.TXID] = tx


    def remove_spent_transactions(self):
        for txid_index in self.spent_transactions_list:
            if txid_index[0].hex() in self.utxos:
                if len(self.utxos[txid_index[0].hex()].tx_out) < 2:
                    print(f'Transaction Deleted: {txid_index[0].hex()}')
                    del self.utxos[txid_index[0].hex()]
                else:
                    prev_tran = self.utxos[txid_index[0].hex()]
                    self.utxos[txid_index[0].hex()] = prev_tran.tx_out.pop(txid_index[1])


    def read_transactions_from_mempool(self):

        self.BlockSize = 80
        self.TXID = []
        self.addTransactionsInBlock = []
        self.spent_transactions_list = []

        for tx in self.MemPool:
            self.TXID.append(bytes.fromhex(tx))
            self.addTransactionsInBlock.append(self.MemPool[tx])
            self.BlockSize += len(self.MemPool[tx].serialize())


            for spent in self.MemPool[tx].tx_inp:
                self.spent_transactions_list.append([spent.prev_tx, spent.prev_index])

    def remove_transactions_from_mempool(self):
        for tx in self.TXID:
            if tx.hex() in self.MemPool:
                del self.MemPool[tx.hex()]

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

    def claculate_fee(self):
        self.input_amt = 0
        self.output_amt = 0

        for Txid_index in self.spent_transactions_list:
            if Txid_index[0].hex() in self.utxos:
                self.input_amt += self.utxos[Txid_index[0].hex()].tx_out[Txid_index[1]].amt

        for tx in self.addTransactionsInBlock:
            for tx_out in tx.tx_out:
                self.output_amt += tx_out.amt

        self.fee = self.input_amt - self.output_amt

    def addblock(self, BlockHg, prevBlockHash):

        self.read_transactions_from_mempool()
        self.claculate_fee()
        timestamp = int(time.time())
        
        coinbaseins = CoinBaseTx(BlockHg)
        coinBaseTx = coinbaseins.CoinBaseTrasaction()
        self.BlockSize += len(coinBaseTx.serialize())

        coinBaseTx.tx_out[0].amt = coinBaseTx.tx_out[0].amt + self.fee

        self.TXID.insert(0, bytes.fromhex(coinBaseTx.id()))
        self.addTransactionsInBlock.insert(0, coinBaseTx)


        merkleroot = merkle_root(self.TXID)[::-1].hex()
        Blockheader = BlockHeader(VERSION, prevBlockHash, merkleroot, timestamp,self.bits)
        Blockheader.mine(self.current_target)

        self.remove_spent_transactions()
        self.remove_transactions_from_mempool()
        self.store_utxos_incache()
        self.convert_to_JSON()

        print(f'Block {BlockHg} mined sucessfully with nonce value of {Blockheader.nonce}')
        self.write_DB([Block(BlockHg, self.BlockSize , Blockheader.__dict__,1, self.TxJson).__dict__])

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

        webapp = Process(target=main, args=(utxos, MemPool, 5000))
        webapp.start()

        blockchain = Blockchain(utxos, MemPool)
        blockchain.main()


     