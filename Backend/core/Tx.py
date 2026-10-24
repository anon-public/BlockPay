from Backend.core.Script import Script
from Backend.util.util import little_Endian, bytes_needed, Decode_Base58, Little_to_int,encode_varint,Hash256

Zero_Hash = b'\0' * 32
Reward = 30

Private_Key = '98336546761096846005941265186865684939285978290703428440780084325998657990615'
Miner_Address = '1CNwjrUpbVxV1jn6KPxdRGdPdykDU5uWiG'
SIGN_HASH = 1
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
        CoinBaseTx = Tx(1, txs_inp,txs_out, 0)
        CoinBaseTx.TXID = CoinBaseTx.id()

        return CoinBaseTx


class Tx:
    def __init__(self, version,tx_inp, tx_out, lockTime):
        self.version = version
        self.tx_inp = tx_inp    # Use Bitcoins
        self.tx_out = tx_out    # Send Bitcoins 
        self.lockTime = lockTime   # Predefines time to put transaction until block is mined


    def serialize(self):
        result = little_Endian(self.version, 4)
        result += encode_varint(len(self.tx_inp))

        for tx_in in self.tx_inp:
            result += tx_in.serialize()

        result += encode_varint(len(self.tx_out))

        for tx_ot in self.tx_out:
            result += tx_ot.serialize()

        result += little_Endian(self.lockTime, 4)

        return result

    def sign_hash(self,input_index, script_pubKey):
        s = little_Endian(self.version, 4)
        s += encode_varint(len(self.tx_inp))


        for i,tx_in in enumerate(self.tx_inp):
            if i == input_index:
                s += TxIn(tx_in.prev_tx, tx_in.prev_index, script_pubKey).serialize()
            else:
                 s += TxIn(tx_in.prev_tx, tx_in.prev_index).serialize()

        s += encode_varint(len(self.tx_out))

        for tx_out in self.tx_out:
            s += tx_out.serialize()
        s += little_Endian(self.lockTime, 4)
        s += little_Endian(SIGN_HASH, 4)
        h256 = Hash256(s)
        return int.from_bytes(h256, 'big')
    

    def sign_input(self, input_index,private_key, script_pubKey):
        z = self.sign_hash(input_index, script_pubKey)
        der = private_key.sign(z).der()
        sig = der + b'\x01'        
        # SIGN_HASH.to_bytes(1, 'big')
        sec = private_key.point.sec()
        self.tx_inp[input_index].script_sig = Script([sig,sec])

        
    def verify_input(self, input_index, script_pubKey):
        tx_inp = self.tx_inp[input_index]
        z = self.sign_hash(input_index, script_pubKey)
        combined = tx_inp.script_sig + script_pubKey
        return combined.evaluate(z)


    def is_coinbase(self):
        if len(self.tx_inp) != 1:
            return False
        first_inp = self.tx_inp[0]

        if first_inp.prev_tx != b'\x00' * 32:
            return False    

        if first_inp.prev_index != 0xFFFFFFFF:
            return False
        return True

    def Hash(self):
        return Hash256(self.serialize())[::-1]

    def id(self):
        return self.Hash().hex()


    def to_dict(self):

        for tx_index, tx_in in enumerate(self.tx_inp):
            if self.is_coinbase():
                tx_in.script_sig.cmds[0] = Little_to_int(tx_in.script_sig.cmds[0])

            tx_in.prev_tx = tx_in.prev_tx.hex()

            for index, cmd in enumerate(tx_in.script_sig.cmds):
                if isinstance(cmd, bytes):
                    tx_in.script_sig.cmds[index] = cmd.hex()

            tx_in.script_sig = tx_in.script_sig.__dict__
            self.tx_inp[tx_index] = tx_in.__dict__



        for index, tx_ot in enumerate(self.tx_out):
            tx_ot.script_publickey.cmds[2] = tx_ot.script_publickey.cmds[2].hex()
            tx_ot.script_publickey = tx_ot.script_publickey.__dict__
            self.tx_out[index] = tx_ot.__dict__

        # if self.is_coinbase():
        #     self.tx_inp[0].prev_tx = self.tx_inp[0].prev_tx.hex()
        #     self.tx_inp[0].script_sig.cmds[0] = Little_to_int(self.tx_inp[0].script_sig.cmds[0])
        #     self.tx_inp[0].script_sig = self.tx_inp[0].script_sig.__dict__
        #     self.tx_inp[0] = self.tx_inp[0].__dict__

        # self.tx_out[0].script_publickey.cmds[2] = (self.tx_out[0].script_publickey.cmds[2].hex())
        # self.tx_out[0].script_publickey = self.tx_out[0].script_publickey.__dict__
        # self.tx_out[0] = self.tx_out[0].__dict__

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



    def serialize(self):
        result = self.prev_tx[::-1]
        result += little_Endian(self.prev_index, 4)
        result += self.script_sig.serialize()
        result += little_Endian(self.sequence, 4)
        return result





class TxOut:
    def __init__(self, amt, script_publickey):
        self.amt  = amt
        self.script_publickey = script_publickey


    def serialize(self):
        result = little_Endian(self.amt, 8)
        result += self.script_publickey.serialize()
        return result