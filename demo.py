"""Compile, deploy and exercise StudentRegistry on a fresh in-memory EVM."""

from pathlib import Path

from eth_tester import EthereumTester, PyEVMBackend
from eth_tester.exceptions import TransactionFailed
from solcx import compile_files, install_solc
from web3 import EthereumTesterProvider, Web3

VERSION = "0.8.28"
SOURCE = Path(__file__).with_name("StudentRegistry.sol")


def expect_revert(call, reason):
    try:
        call.call()
    except TransactionFailed as error:
        assert str(error).endswith(reason), error
        print(f"PASS  {call.fn_name}: reverted ({reason})")
    else:
        raise AssertionError(f"{call.fn_name}: expected a revert")


def main():
    install_solc(VERSION)
    compiled = next(iter(compile_files([SOURCE], output_values=["abi", "bin"],
                                      solc_version=VERSION).values()))
    print(f"PASS  Compiled StudentRegistry.sol with solc {VERSION}")
    w3 = Web3(EthereumTesterProvider(EthereumTester(PyEVMBackend())))
    w3.eth.default_account = w3.eth.accounts[0]
    factory = w3.eth.contract(abi=compiled["abi"], bytecode=compiled["bin"])

    def transact(call, name):
        receipt = w3.eth.wait_for_transaction_receipt(call.transact())
        assert receipt.status == 1
        print(f"PASS  {name}: status={receipt.status}, block={receipt.blockNumber}")
        print(f"      tx: {Web3.to_hex(receipt.transactionHash)}")
        return receipt

    deployment = transact(factory.constructor(), "Deploy")
    assert w3.eth.get_code(deployment.contractAddress)
    print(f"      contract: {deployment.contractAddress}")
    registry = w3.eth.contract(address=deployment.contractAddress, abi=compiled["abi"]).functions

    before = (101, "Demo Student", 21, "Computer Science")
    after = (101, "Demo Student", 22, "Software Engineering")
    transact(registry.addStudent(*before), "addStudent")
    first = tuple(registry.getStudent(101).call())
    assert first == before
    print(f"PASS  getStudent(101) after add:    {first}")
    transact(registry.updateStudent(*after), "updateStudent")
    second = tuple(registry.getStudent(101).call())
    assert second == after
    print(f"PASS  getStudent(101) after update: {second}")

    expect_revert(registry.addStudent(*before), "Student already exists")
    expect_revert(registry.getStudent(999), "Student does not exist")
    expect_revert(registry.updateStudent(999, "Missing", 20, "CS"),
                  "Student does not exist")
    assert tuple(registry.getStudent(101).call()) == after
    print("PASS  Existing data remains unchanged after rejected operations")


if __name__ == "__main__":
    main()
