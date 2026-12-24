# Student Registry — Blockchain Assignment 4B

`StudentRegistry.sol` stores each student's ID, name, age and department. `addStudent`
rejects duplicate IDs. `updateStudent` changes the name, age and department without
changing the ID. `getStudent` returns all four fields. Update and read both revert
for unknown IDs. A separate existence mapping allows ID zero without confusing it
with a missing record.

This assignment uses fictional student data on a disposable local EVM. The
contract does not restrict callers by role and is not intended to store real
student records on a public blockchain.

## Reproduce locally

In a Python virtual environment:

```sh
python -m pip install -r requirements.txt
python demo.py
```

The demo downloads Solidity 0.8.28 from the official Solidity binary service if
needed. It deploys using Web3.py and Py-EVM and checks the returned records and
expected reverts. No wallet, funds or public network are needed.

The evidence files are `01-compile-deploy.png`, `02-add-update-retrieve.png`,
and the plain-text `demo-output.txt` from the same local run.

## Reproduce in Remix

Open `StudentRegistry.sol` in [Remix](https://remix.ethereum.org/), select
compiler 0.8.28, compile, and deploy `StudentRegistry` using Remix VM (Osaka).

1. Call `addStudent(101, "Demo Student", 21, "Computer Science")`.
2. Call `getStudent(101)` and check the original values.
3. Call `updateStudent(101, "Demo Student", 22, "Software Engineering")`.
4. Call `getStudent(101)` again and check that the ID is still 101 and the age
   and department were updated.

### Remix IDE screenshots

| Step | Evidence |
| --- | --- |
| Compile | [Successful Solidity 0.8.28 compilation](03-remix-compile.png) |
| Deploy | [Deployed contract and constructor transaction](04-remix-deploy.png) |
| Add and read | [ID 101 returns age 21 and Computer Science](05-remix-add-read.png) |
| Update and read | [ID 101 returns age 22 and Software Engineering](06-remix-update-read.png) |
