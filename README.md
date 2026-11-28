# BlockPay

## Overview
A Python blockchain simulation with a React Native mobile application. The project combines implementation of core Blockchain concepts with a mobile application that renders its dashboard from XML supplied by a Flask API.

> The project is intended for learning and experimentation. It is not an audited blockchain implementation and should not be used to store real funds or private production keys.

### Main features

* Wallet functionality for key generation and management.
* Transaction creation, input verification, and memory pool management.
* Block headers, transaction serialization, Merkle root calculation, and proof of work mining.
* SHA 256 hashing and Bitcoin style HASH160 address implementation.
* A UTXO based transaction model.
* Peer to peer node communication and block propagation.
* Conflict handling between competing miners or nodes.
* Multiprocessing to run the Flask service alongside the mining process and share transaction state.
* A React Native application with XML based dashboard rendering from schema.
* Local caching for schemas, API data, and user drafts.
* A Flask API that connects the mobile application to the existing wallet transaction flow.

## Architecture

The application has three main parts: the Python blockchain, the Flask mobile API, and the Expo mobile client.

<div align='center'>

```text
        React Native mobile app
        |
         | 
        v
        Ngrok tunnel during remote development
        |
        v
        Flask mobile API
        |
        v
        Existing wallet route and SendBTC logic
        |
        v
        Transaction verification
        |
        v
        Shared memory pool and UTXO state
        |
        v
        Blockchain mining process
        |
        v
        Block storage

```
</div>
The blockchain launcher creates shared UTXO and memory pool dictionaries through Python multiprocessing Manager. It starts the Flask application in a separate process and then runs the blockchain mining loop. This allows the Flask process and the mining process to access the same transaction state.

## Tech stack

* **Blockchain backend:** Python.
* **API server:** Flask.
* **Cryptographic operations:** SHA 256, elliptic curve operations, and HASH160 style hashing where implemented.
* **Blockchain data:** Blocks, block headers, transactions, UTXOs, memory pool, and database layer.
* **Parallel execution:** Python multiprocessing and Manager shared objects.
* **Mobile framework:** React Native.
* **Mobile tooling:** Expo SDK 58, with Expo `58.0.26` in the current project context.
* **UI runtime:** React `19.3.0` and React Native `0.88.1` in the current project context.
* **Navigation:** Expo Router.
* **Language:** JavaScript.
* **Local key and value storage:** AsyncStorage.
* **Protected local storage:** Expo SecureStore.
* **Local database:** Expo SQLite.
* **Dynamic interface:** XML schema and custom React Native renderer.

## Project structure

```text
BlockChain_Project/
  BlockChain.py
    Backend/
      core/
        DB/
        EllipticCurve/
        Block.py
        BlockHeader.py
        Blockchain.py
        Script.py
        Tx.py
      util/
      util.py
    Client/
      SendBTC.py
      account.py
    Frontend1/
        run.py
        BlockPay/
            app/
            _layout.jsx
            index.jsx
            onboarding.jsx
            dashboard.jsx
            src/
                config.js
                boot.js
                session.js
                schemaService.js
                actions.js
                storage/
                    kv.js
                    secure.js
                    db.js
                    schemaCache.js
                    apiCache.js
                    drafts.js
                hooks/
                    useCachedFetch.js
                engine/
                    forms.js
                components/
                    DXInput.jsx
                    DXDataGrid.jsx
    app.json
    package.json
```

## Backend

The backend is written in Python and _demonstrates_ core blockchain operations.

### Blockchain and consensus simulation

The blockchain implementation includes the following concepts:

* __Core data structures:__ Implements blocks and headers (version, previous block hash, Merkle root, timestamp, target bits, nonce), SHA-256 hashing, transaction serialization, and transaction IDs.

* __Validation & state:__ Tracks available UTXOs, verifies transaction inputs against referenced outputs and locking scripts, and queues unconfirmed transactions in a memory pool.

* __Mining & persistence:__ Supports coinbase creation, fee calculation, Proof-of-Work mining (searching for a valid nonce under the target), and block storage via a database layer.

* __Network simulation:__ Models peer communication, block propagation, and conflict handling.

* __Scope limit:__ Designed to demonstrate blockchain principles; its consensus, networking, storage, and security do not match the production Bitcoin network.

> The implementation is designed to demonstrate blockchain principles. Its consensus, networking, storage, and security properties should not be assumed to match the full Bitcoin network.

### Wallet and transaction flow

* __Transaction lifecycle:__ The Client-side SendBTC component builds transactions from sender/receiver addresses, amount, and available UTXOs; the Flask wallet route validates inputs and adds valid transactions to the shared memory pool.

### Flask mobile API

The Flask application exposes mobile endpoints through the mobile Blueprint.

### `GET /api/schema/dashboard`

Returns the dashboard XML and renderer version information. This endpoint is implemented.

### `POST /api/send`

Accepts transaction details and forwards them to the existing wallet flow. The endpoint is implemented, but its route integration should be verified.

### `GET /api/transactions`

Returns recent transaction information for the dashboard. The current response is sample data and must be connected to the real memory pool or database.

## Frontend

The mobile client is built with React Native and Expo.

### Onboarding and dashboard

The application includes an onboarding flow and a dashboard. The onboarding completion flag is stored locally. At startup, the entry route runs the boot process, reads the session state, restores the saved draft, and loads the dashboard schema.

The dashboard is rendered from XML provided by the Flask schema endpoint. This makes it possible to change supported dashboard layouts on the backend without hardcoding every form and data grid in the mobile application.

### Transaction submission

The mobile form collects:

* `fromAddress`
* `toAddress`
* `Amount`

## Dynamic UI rendering

* __Custom XML renderer:__ Maps backend XML schemas—defining inputs, labels, buttons, data sources, columns, and freshness settings—to React Native components.

* Supported elements:

    **`DXView:`** Layout container

    **`DXText:`** Text display

    **`DXInput:`** Controlled form input

    **`DXButton:`** User action trigger

    **`DXDataGrid:`** Cached tabular data display

* __Version compatibility:__ Compares the app's renderer version against the backend's minimum renderer version to prevent older clients from trying to render unsupported schema elements.

* __Bundled fallback XML:__ Provides a basic interface when the backend schema cannot be loaded; it must remain compatible with the renderer version shipped in the app.

## Persistence and cache

The frontend uses different storage systems for different kinds of data. Sensitive values, normal preferences, drafts, and API results should not all be stored in the same place.

* **AsyncStorage wrapper:** Simple local key and value persistence for the onboarding flag and JSON drafts.
* **Expo SecureStore:** Protected local key and value storage for a future authentication token.
* **Expo SQLite:** Structured local persistence for the schema cache and API cache.

* __Schema cache:__ Stores the most recently usable XML schema and version metadata. The app loads the cached schema first while refreshing from the backend, checking version and minimum renderer fields for compatibility.

* __API data cache:__ Stores responses with a configurable TTL (e.g., 30 seconds on XML data grids) so cached data displays while a refresh runs.

* __Draft persistence:__ Debounces form saves by 600 ms rather than writing on every keystroke, restores saved drafts on startup, and clears both form state and draft after a confirmed submission.

* __Offline behaviour:__ Launches after a prior online load use cached schemas and API data where available.

## Setup and run

### Requirements

* Python 3.10.12 or a compatible Python version(view requirements.txt).
* Node.js.
* Expo Go.
* Ngrok

### 1. Start the Python backend

Open a terminal in the directory containing `BlockChain.py`.

Create and activate a Python virtual environment if the project does not already have one:

Open the Python interpreter by running `python`, then execute:

```python
import venv
venv.EnvBuilder(with_pip=True).create(".venv")
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the backend dependencies listed by the project in `requirements.txt`

Start the blockchain application:

```bash
python BlockChain.py
```
Mining will start.

### 2. Start Ngrok

In a second terminal, run

```bash
ngrok http 5000
```

Copy the HTTPS address and paste in `.env` file besides `package.json`

```env
EXPO_PUBLIC_API_URL=https://example.ngrok.app
```

### 5. Start the mobile application

Open a third terminal in the directory containing the mobile `package.json`:

```bash
npm install
npx expo start
```

Scan the QR code with Expo Go and test the application.

## Secure storage and authentication status

When authentication is implemented, the expected flow is:

1. The user signs in through a backend authentication endpoint.
2. The backend validates the credentials and issues a token.
3. The mobile application stores the returned token using the secure storage utility.
4. Protected API requests send the token in an authorization header.
5. The backend verifies the token before allowing protected operations.
6. Logout clears the token and resets form state and any user specific cached records.

### SecureStore contribution guidance

When adding authentication, use the existing secure storage utility rather than creating a second token storage mechanism. Store only the token returned by the backend. Do not create a hardcoded app wide secret and do not treat a client side value as proof of identity. Add backend token verification before protecting transaction or account endpoints.

## Current limitations and next steps

* Authentication is not implemented. SecureStore is prepared for future token storage only.
* The `/api/transactions` endpoint currently returns sample data. Connect it to the actual memory pool or blockchain database before presenting it as transaction history.
* Confirm that the wallet route path matches the path used internally by `/api/send`.
* Add a transaction status endpoint so the mobile client can distinguish accepted, mined, and confirmed transactions.
* Add backend authorization, request limits, and stronger validation before exposing the API beyond local development.
* Test offline startup, schema version upgrades, draft restoration, and cache expiry on a physical device.
