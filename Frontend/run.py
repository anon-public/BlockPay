from flask import Flask, request, jsonify
from Client.SendBTC import SendBTC

app = Flask(__name__)
@app.route("/api/wallet", methods=["POST"])
def api_wallet():
    data = request.get_json(force=True)
    fromAddress = data.get("fromAddress")
    toAddress = data.get("toAddress")
    Amount = int(data.get("Amount", 0))

    sendCoin = SendBTC(fromAddress, toAddress, Amount, UTXOS)
    TxObj = sendCoin.PrepTransaction()

    if not TxObj:
        return jsonify({"ok": False, "message": "Invalid Transaction"}), 400

    scriptPubKey = sendCoin.script_publickey(fromAddress)
    verified = True

    for index in range(len(TxObj.tx_inp)):
        if not TxObj.verify_input(index, scriptPubKey):
            verified = False
            break

    if verified:
        MEMPOOL[TxObj.TxId] = TxObj
        return jsonify({
            "ok": True,
            "message": "Transaction added to Memory Pool",
            "txId": TxObj.TxId
        }), 200

    return jsonify({"ok": False, "message": "Transaction Verification Failed"}), 400



def main(utxos, MemPool):
    global UTXOS
    global MEMPOOL
    UTXOS = utxos
    MEMPOOL = MemPool
    app.run()