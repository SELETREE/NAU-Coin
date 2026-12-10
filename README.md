<img src="LOGO.png" width="300" alt="NAU Logo">

# New Gold (NAU)

**EXPERIMENTAL TESTNET:** not audited. Coins have no value and will not carry over to any launch.

**Testnet status:** 117 test blocks (146.25 test NAU) mined on a single computer. Not independently verified. Test coins have no value and will not carry over.

NAU is a proof-of-work coin with no premine and no admin keys, built on the same code as NHC with new money rules.

## Rules
- Maximum supply: 21,000,000 NAU. About 20,999,998.9 are ever issued, because rewards round down, as in Bitcoin.
- Reward: 1.25 NAU per block, halving every 8,400,000 blocks (about 4 years). That is 5 NAU per minute, the same emission rate as Bitcoin.
- Block time: 15 seconds (Bitcoin: 10 minutes), retargeted every block. Up to 500 transactions per block.
- Minimum fee: 0.0001 NAU. Miners earn fees only once rewards reach zero.
- Addresses start with `nau1`. Argon2id proof of work (16 MiB). Default port 9444.

## Run (Windows: use `py` instead of `python`)

    pip install -r requirements.txt
    python -m pytest -q
    python wallet.py new
    python node.py --mine ADDRESS
    python wallet.py balance ADDRESS

## Fair launch
Before a real launch, set `timestamp` in the future and `seed` to something nobody could know early
(e.g. `NAU-mainnet-` plus a Bitcoin block hash from launch time). Publish both. Every node uses the same file.

## Prototype limits (not ready to hold value)
- No security audit. Weak DoS protection and no peer scoring.
- 15 s blocks on a simple network layer cause more competing blocks (orphans) than Bitcoin.
- Argon2id raises the cost of ASICs/GPUs but does not rule them out.
- A small network is easy to 51% attack. Traffic is unencrypted. Mining uses one thread.

## Testnet status
Mined 117 test blocks on a single computer (146.25 test NAU). Single-node testnet only; not independently verified. Test coins have no value and will not carry over.
