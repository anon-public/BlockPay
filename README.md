
<div align='center'>
<img width="165" height="166" alt="Logo-dark" src="https://github.com/user-attachments/assets/6cea67d2-4167-49b1-864a-083414f524ca" />

### BlockPay
   
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![React Native](https://img.shields.io/badge/React_Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Expo](https://img.shields.io/badge/Expo-000020?style=for-the-badge&logo=expo&logoColor=white)  \
![Expo SQLite](https://img.shields.io/badge/Expo_SQLite-000020?style=for-the-badge&logo=sqlite&logoColor=white)
![Async Storage](https://img.shields.io/badge/Async_Storage-764ABC?style=for-the-badge&logo=react&logoColor=white)
![XML Schema](https://img.shields.io/badge/XML_Schema-FF6600?style=for-the-badge&logo=xml&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)



</div>

# Demo
<div align='center'>
   
https://github.com/user-attachments/assets/7e9b7d14-e708-4fb0-bdda-77dd0a8ab063
</div>


# Table of Contents

1. [Overview](oOverview)
2. [Main features](#main-features)
3. [Architecture](#architecture)
4. [Tech stack](#tech-stack)
5. [Backend](#backend)
6. [Frontend](#frontend)
7. [Setup and run](#setup-and-run)
9. [Current limitations](#current-limitations)


## Overview
A Python blockchain simulation with a React Native mobile application. The project combines implementation of core Blockchain concepts with a mobile application that renders its dashboard from XML supplied by a Flask API.

> The project is intended for learning and experimentation. It is not an audited blockchain implementation and should not be used to store real funds or private production keys.

## Main features

* Wallet functionality for key generation and management.
* Transaction creation, input verification, and memory pool management.
* Block headers, transaction serialization, Merkle root calculation, and proof-of-work mining.
* SHA-256 hashing and Bitcoin-style HASH160 address implementation.
* A UTXO-based transaction model.
* Peer-to-peer node communication and block propagation.
* Conflict handling between competing miners or nodes.
* Multiprocessing to run the Flask service alongside the mining process and share transaction state.
* A React Native application with XML-based dashboard rendering from schema.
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
* **Cryptographic operations:** SHA-256, elliptic curve operations, and HASH160-style hashing.
* **Parallel execution:** Python multiprocessing and Manager shared objects.
* **Mobile framework:** React Native.
* **Mobile tooling:** Expo SDK 58, with Expo 58.0.26.
* **UI runtime:** React 19.3.0 and React Native 0.88.1.
* **Navigation:** Expo Router.
* **Language:** JavaScript.
* **Local key-value storage:** AsyncStorage.
* **Protected local storage:** Expo SecureStore.
* **Local database:** Expo SQLite.
* **Dynamic interface:** XML schema and custom React Native renderer.

## Project structure

```text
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

The backend is written in Python and demonstrates core blockchain operations.

### Blockchain and consensus simulation

The blockchain implementation includes the following concepts:

* **Core data structures:** Implements blocks and headers (version, previous block hash, Merkle root, timestamp, target bits, nonce), SHA-256 hashing, transaction serialization, and transaction IDs.
* **Validation & state:** Tracks available UTXOs, verifies transaction inputs against referenced outputs and locking scripts, and queues unconfirmed transactions in a memory pool.
* **Mining & persistence:** Supports coinbase creation, fee calculation, Proof-of-Work mining (searching for a valid nonce under the target), and block storage via a database layer.
* **Network simulation:** Models peer communication, block propagation, and conflict handling.
* **Scope limit:** Designed to demonstrate blockchain principles; its consensus, networking, storage, and security do not match the production Bitcoin network.

> The implementation is designed to demonstrate blockchain principles. Its consensus, networking, storage, and security properties should not be assumed to match the full Bitcoin network.

### Wallet and transaction flow

* __Transaction lifecycle:__ Transaction lifecycle: The Client-side SendBTC component builds transactions from sender/receiver addresses, amount, and available UTXOs; the Flask wallet route validates inputs and adds valid transactions to the shared memory pool.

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

* __Version compatibility:__ Compares the app’s renderer version against the backend’s minimum renderer version to prevent older clients from trying to render unsupported schema elements.

*  __Fallback XML:__ Provides a basic interface when the backend schema cannot be loaded; it must remain compatible with the renderer version shipped in the app.

## Persistence and cache

The frontend uses different storage systems for different kinds of data. Sensitive values, normal preferences, drafts, and API results should not all be stored in the same place.

* **AsyncStorage wrapper:** Simple local key-value persistence for the onboarding flag and JSON drafts.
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

## Current limitations

* Authentication is not implemented. SecureStore is prepared for future token storage only.
* The `/api/transactions` endpoint currently returns sample data. Connect it to the actual memory pool or blockchain database before presenting it as transaction history.
* Confirm that the wallet route path matches the path used internally by `/api/send`.
* Add a transaction status endpoint so the mobile client can distinguish accepted, mined, and confirmed transactions.
* Add backend authorization, request limits, and stronger validation before exposing the API beyond local development.
* Test offline startup, schema version upgrades, draft restoration, and cache expiry on a physical device.
