
from Backend.core.Script import Script




class Tx:
    def __init__(self, version,tx_inp, tx_out, lockTime):
        self.version = version
        self.tx_inp = tx_inp    # Use Bitcoins
        self.tx_out = tx_out    # Send Bitcoins 
        self.lockTime = lockTime   # Predefines time to put transaction until block is mined

class TxIn:
    def __init__(self, prev_tx,prev_index, script_sig, sequence = 0xffffffff):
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