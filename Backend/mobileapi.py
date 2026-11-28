from flask import Blueprint, current_app, jsonify, request

SCHEMA_VERSION = 1 
MIN_RENDERER = 1

mobile = Blueprint("mobile", __name__, url_prefix="/api")

SCHEMA = """<DXView>
  <DXText variant="title" text="Send coins" />
  <DXInput name="fromAddress" label="From" placeholder="Your address" />
  <DXInput name="toAddress" label="To" placeholder="Receiver address" />
  <DXInput name="Amount" label="Amount" placeholder="0.00" keyboardType="numeric" />
  <DXButton label="Send" onPress="submitTransaction" />
  <DXText variant="muted" text="Recent transactions" />
  <DXDataGrid dataSourceUrl="/api/transactions" columns="date,amount,status" ttl="30" onRowClick="openTransaction" />
</DXView>"""


@mobile.get("/schema/dashboard")
def schema():
    return jsonify(version=SCHEMA_VERSION, minRenderer=MIN_RENDERER, xml=SCHEMA)


@mobile.post("/send")
def send():
    payload = request.get_json(silent=True) or request.form

    data = {
    key: str(payload.get(key, "")).strip()
    for key in ("fromAddress", "toAddress", "Amount")}
    if not all(data.values()):
        return jsonify(ok=False, message="All fields are required."), 400
    try:
        if float(data["Amount"]) <= 0:
            raise ValueError
    except ValueError:
        return jsonify(ok=False, message="Amount must be above 0."), 400
    html = current_app.test_client().post("/wallet", data=data).get_data(as_text=True)
    if "Invalid Transaction" in html:
        return jsonify(ok=False, message="The node rejected this transaction."), 400
    return jsonify(ok=True, message="Transaction added to the memory pool.")


@mobile.get("/transactions")
def transactions():
    # TODO: replace with real data from your chain or mempool objects.
    return jsonify([{"date": "2026/11/22", "amount": 10, "status": "ok"}])

