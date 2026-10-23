from Backend.util.util import Decode_Base58
from Backend.core.Script import Script
from Backend.core.Tx import TxIn,TxOut,Tx
from Backend.core.DB.DB import AccountDB
from Backend.core.EllepticCurve.EllepticCurve import PrivateKey

import time

class SendBTC:
    def __init__(self, fromacc, toacc, amt, UTXOS):
        self.COIN = 100000000
        self.FromPublicAddress = fromacc
        self.toacc = toacc
        self.amt = amt
        self.UTXOS = UTXOS

    def script_publickey(self, PublicAddress):
       h160 = Decode_Base58(PublicAddress)
       script_pubkey = Script().p2pkh_script(h160)
       return script_pubkey


    def getPrivateKey(self):
        Allaccounts = AccountDB().read()
        for account in Allaccounts:
            if account['Public_Address'] == self.FromPublicAddress:
                return account['privatekey']

    def prepTxIn(self):
        TxIns = []
        self.Total = 0

        self.FromAddress_script_pubkey = self.script_publickey(self.FromPublicAddress)
        self.PubHash = self.FromAddress_script_pubkey.cmds[2]

        newutxos = []
        try:
            while len(newutxos) < 1:
                newutxos = dict(self.UTXOS)
                time.sleep(2)
        except Exception as e:
                print('Error in cenverting Dict to normal Dict')
    
        for Txbyte in newutxos:
            if self.Total < self.amt:
                TxObj = newutxos[Txbyte]

            for index,txout in enumerate(TxObj.tx_out):
                if txout.script_publickey.cmds[2] == self.PubHash:
                    self.Total += txout.amt
                    prev_tx = bytes.fromhex(TxObj.id())
                    TxIns.append(TxIn(prev_tx,index))

            else:
                break 

        self.isBalanceEnought = True
        if self.Total < self.amt:
            self.isBalanceEnought = False

        return TxIns

    def prepTxOut(self):
        TxOuts = []
        to_script_publickey =  self.script_publickey(self.toacc)
        TxOuts.append(TxOut(self.amt, to_script_publickey))

        self.fee = 1000
        self.changeamt = self.Total - self.amt - self.fee

        TxOuts.append(TxOut(self.changeamt, self.FromAddress_script_pubkey))
        return TxOuts

    def SignIn(self):
        secret = self.getPrivateKey()
        priv = PrivateKey(secret= secret)

        for index,input in enumerate(self.TxIns):
            self.TxObj.sign_input(index,priv, self.FromAddress_script_pubkey)

        return True


    def PrepTransaction(self):
        self.TxIns =  self.prepTxIn()
        if self.isBalanceEnought:
            self.TxOuts = self.prepTxOut()
            self.TxObj  = Tx(1, self.TxIns, self.TxOuts, 0)
            self.TxObj.TXID = self.TxObj.id()
            self.SignIn()
            return self.TxObj


        return False