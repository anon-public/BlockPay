# Add to the existing Flask app: from mobile_api import mobile; app.register_blueprint(mobile)
# Reuse the existing Manager objects. Do not create new ones here.
from flask import Blueprint, jsonify

SCHEMA_VERSION = 1  # bump on every schema change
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


@mobile.get("/transactions")
def transactions():
    # TODO: replace with real data from your chain or mempool objects.
    return jsonify([{"date": "2026/11/22", "amount": 10, "status": "ok"}])

# Run the app with host="0.0.0.0" so the emulator and phone can reach it.
