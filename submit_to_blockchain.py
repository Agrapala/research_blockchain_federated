import json
from web3 import Web3
import time

#Load metadata 
with open("model_metadata.json") as f:
    metadata = json.load(f)

model_hash = metadata["model_hash"]
score = int(metadata["score"]) 

#  Web3 connection 
INFURA_URL = "https://sepolia.infura.io/v3/68b2fb49dbda4903b00ba76025d91cd7"
w3 = Web3(Web3.HTTPProvider(INFURA_URL))

#  Your wallet credentials 
PRIVATE_KEY = "0x7238ccb430a3dba535a4ce0f78821c7445171138465eb07d3510cb54b33cd501"  # 🔐 Never share this!
wallet_address = w3.eth.account.from_key(PRIVATE_KEY).address

# Load contract ABI 
with open("PoCLVoting_abi.json") as f:
    abi = json.load(f)

contract_address = "0xD404dA10d37767CAA9997077d87276137db142e8"
contract = w3.eth.contract(address=contract_address, abi=abi)

# Build & send transaction 
nonce = w3.eth.get_transaction_count(wallet_address)

tx = contract.functions.submitUpdate(model_hash).build_transaction({
    "from": wallet_address,
    "nonce": nonce,
    "gas": 200000,
    "gasPrice": w3.to_wei("30", "gwei")
})

signed_tx = w3.eth.account.sign_transaction(tx, PRIVATE_KEY)

start_time = time.time()
tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
end_time = time.time()

print("📦 Block number:", receipt.blockNumber)
print("✅ Model submitted to blockchain!")
print("🔗 Transaction hash:", w3.to_hex(tx_hash))
print(f"⏱️ Submission time: {end_time - start_time:.2f} seconds")
