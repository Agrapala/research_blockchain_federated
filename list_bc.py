from web3 import Web3
import json

INFURA_URL = "https://sepolia.infura.io/v3/68b2fb49dbda4903b00ba76025d91cd7"
w3 = Web3(Web3.HTTPProvider(INFURA_URL))

contract_address = "0x4b6425318eE2838704997574EE3Bd7981c77E1Fb"
with open("PoCLVoting_abi.json") as f:
    abi = json.load(f)

contract = w3.eth.contract(address=contract_address, abi=abi)

update_count = contract.functions.updateCounter().call()

print("📋 List of Model Submissions:")
for i in range(update_count):
    u = contract.functions.updates(i).call()
    print(f"Update #{i} - Hash: {u[1]}, Score: {u[2]}/{u[3]}, Finalized: {u[4]}")
