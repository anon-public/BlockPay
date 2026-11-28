import sys
sys.path.append('G:\\BlockChain_Project')


from flask import Flask, render_template, request
from Client.SendBTC import SendBTC
from Backend.core.Tx import Tx
from Backend.mobileapi import mobile

app = Flask(__name__)

app.register_blueprint(mobile)
@app.route("/", methods=["GET", "POST"])
def wallet():
    message = ""
    if request.method == "POST":
        FromAddress = request.form.get("fromAddress")
        ToAddress = request.form.get("toAddress")
        Amount = request.form.get("Amount", type=int)
        sendCoin = SendBTC(FromAddress, ToAddress, Amount, UTXOS)
        TxObj = sendCoin.prepareTransaction()

        scriptPubKey = sendCoin.scriptPubKey(FromAddress)
        verified = True

        if not TxObj:
            message = "Invalid Transaction"

        if isinstance(TxObj, Tx):
            for index, tx in enumerate(TxObj.tx_ins):
                if not TxObj.verify_input(index, scriptPubKey):
                    verified = False

            if verified:
                MEMPOOL[TxObj.TxId] = TxObj
                message = "Transaction added in memory Pool"

    return render_template("wallet.html", message=message)


def main(utxos, MemPool, port=5000):
    global UTXOS
    global MEMPOOL

    UTXOS = utxos
    MEMPOOL = MemPool

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
        use_reloader=False
    )


