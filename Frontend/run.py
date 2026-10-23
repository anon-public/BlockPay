from flask import Flask, render_template, request
from Client.SendBTC import SendBTC
from Backend.core.Tx import Tx

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def wallet():
    message = ""
    if request.method == "POST":
        FromAddress = request.form.get("fromacc")
        ToAddress = request.form.get("toacc")
        Amount = request.form.get("amt", type=int)
        sendCoin = SendBTC(FromAddress, ToAddress, Amount, UTXOS)
        TxObj = sendCoin.PrepTransaction()

        scriptPubKey = sendCoin.script_publickey(FromAddress)
        verified = True

        if not TxObj:
            message = "Invalid Transaction"

        if isinstance(TxObj, Tx):
            for index, tx in enumerate(TxObj.tx_inp):
                if not TxObj.verify_input(index, scriptPubKey):
                    verified = False

            if verified:
                MEMPOOL[TxObj.TXID] = TxObj
                message = "Transaction added in memory Pool"

    return render_template("wallet.html", message=message)


def main(utxos, MemPool):
    global UTXOS
    global MEMPOOL
    UTXOS = utxos
    MEMPOOL = MemPool
    app.run()