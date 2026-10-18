from Backend.core.Script import Script
from Backend.util.util import little_Endian, bytes_needed, Decode_Base58, Little_to_int

Zero_Hash = b'\0' * 32
Reward = 30

Private_Key = '16344080726543923056887828493104217128856857017452565420625312169834157753006'
Miner_Address = '1NT4u1tRZsndh26nc58eKbDZ3S7qEv2iMS'

class CoinBaseTx: # Created by miner for Block  mining rewards
    def __init__(self, Hg):
        self.BlgHgLittle = little_Endian(Hg, bytes_needed(Hg))

    def CoinBaseTrasaction(self):
        prev_tx = Zero_Hash
        prev_index = 0xffffffff

        txs_inp = []
        txs_inp.append(TxIn(prev_tx, prev_index))
        txs_inp[0].script_sig.cmds.append(self.BlgHgLittle)

        txs_out = []
        tar_amt = Reward * 1000000
        tar_hash160 = Decode_Base58(Miner_Address)
        tar_script = Script.p2pkh_script(tar_hash160)
        txs_out.append(TxOut(amt = tar_amt, script_publickey=tar_script))

        return Tx(1, txs_inp, txs_out, 0)


class Tx:
    def __init__(self, version,tx_inp, tx_out, lockTime):
        self.version = version
        self.tx_inp = tx_inp    # Use Bitcoins
        self.tx_out = tx_out    # Send Bitcoins 
        self.lockTime = lockTime   # Predefines time to put transaction until block is mined

    def is_coinbase(self):
        if len(self.tx_inp) != 1:
            return False
        first_inp = self.tx_inp[0]

        if first_inp.prev_tx != b'\x00' * 32:
            return False    

        if first_inp.prev_index != 0xFFFFFFFF:
            return False
        return True

    def to_dict(self):
        if self.is_coinbase():
            self.tx_inp[0].prev_tx = self.tx_inp[0].prev_tx.hex()
            self.tx_inp[0].script_sig.cmds[0] = Little_to_int(self.tx_inp[0].script_sig.cmds[0])
            self.tx_inp[0].script_sig = self.tx_inp[0].script_sig.__dict__
            self.tx_inp[0] = self.tx_inp[0].__dict__

        self.tx_out[0].script_publickey.cmds[2] = (self.tx_out[0].script_publickey.cmds[2].hex())
        self.tx_out[0].script_publickey = self.tx_out[0].script_publickey.__dict__
        self.tx_out[0] = self.tx_out[0].__dict__

        return self.__dict__




class TxIn:
    def __init__(self, prev_tx,prev_index, script_sig=None, sequence = 0xffffffff):
        self.prev_tx = prev_tx
        self.prev_index = prev_index
        self.sequence = sequence

        if script_sig is None:
            self.script_sig = Script()
        else:
            self.script_sig = script_sig
        

class TxOut:
    def __init__(self, amt, script_publickey):
        self.amt  = amt
        self.script_publickey = script_publickey