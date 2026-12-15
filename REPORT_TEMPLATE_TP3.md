# TP 3 — Student Team Report: TDD Relay & CampusPay

**Course:** Engineering Tools — Session 3 (CM3)  
**Institution:** EPITA — School of Engineering and Computer Science  
**Instructor:** Ismail Lachheb  

---

## 👥 Team Information

| Role | Student Full Name | EPITA Login | GitHub Username | Assigned Lead Responsibility |
| :--- | :--- | :--- | :--- | :--- |
| **Student A** | Meeran Sheriff | meeran.sheriff@epita.fr | `@Sheriff-29` | Cycle 1 Tests (RED) & Cycle 3 Logic (GREEN) |
| **Student B** | Harishwar Balamourougane | harishwar.balamouruogane@epita.fr | @Harishwar1203 | Cycle 2 Tests (RED) & Cycle 1 Logic (GREEN) |
| **Student C (shared)** | Meeran Sheriff & Harishwar Balamourougane | Shared | Shared | Cycle 2 Logic & Cycle 3 Tests responsibilities shared |

- **Team / Group ID:** `DSA GROUP 2`
- **Team GitHub Repository:** `https://github.com/Sheriff-29/campuspay`

**Workflow note:** Two members shared the three roles. Meeran prepared the repository and service implementations on separate branches before Harish completed their corresponding tests. This was an adapted relay, not strict test-first development for Cycles 2 and 3. The starter was reconstructed and a completed ZIP was available as a reference; permitted reuse should be confirmed with the instructor. Integration and verification have now been completed. All 21 tests passed, with 94.87% total coverage. Initial setup commit: `d2789a3`.

---

## Part 1: Scaffolding, PyTest Setup & Fixture Architecture

### 1. PyTest Fixture Lifecycle (`yield` vs `return`)
*Explain why your `empty_repo` fixture in `conftest.py` uses `yield` instead of a plain `return`. Describe what happens before the `yield`, during test execution, and after the `yield`:*

> **Answer:**
> We use `yield` because it allows us to perform setup and cleanup in the same fixture. Before `yield`, a new WalletRepository is created. The repository is provided to the test. After the test finishes, `repo.clear()` runs to clean up the data. A normal `return` would not execute cleanup code after it.

### 2. State Isolation & Flaky Tests
*Why is state isolation between tests critical? What would happen if `empty_repo` were scoped as `scope="session"` and tests mutated the same dictionary without cleanup?*

> **Answer:**
> State isolation ensures that each test has independent data. If we used `scope="session"`, multiple tests could share the same repository. Changes made by one test could affect another test, causing unexpected results or flaky tests. Our function-scoped fixture creates a fresh repository for each test.

---

## Part 2: TDD Cycle 1 — Models, Validation & Parametrization

**Tests Lead (RED):** Student A  
**Logic Implementer (GREEN):** Student B  

### 1. Inventory of Tests Designed for Cycle 1

| Test Function Name | Targeted Function / Class | Assertion Type / Expected Behavior |
| :--- | :--- | :--- |
| `test_wallet_creation_valid` | `Wallet` | Valid attributes initialization |
| `test_wallet_creation_negative_balance_raises` | `Wallet` | `NegativeBalanceError` on negative balance |
| `test_calculate_discount_valid` | `calculate_discount` | Parametrized discount calculations |
| `test_calculate_discount_invalid_profile_raises` | `calculate_discount` | `InvalidProfileError` on unrecognized profile |

| `test_wallet_invalid_profile_raises` | `Wallet` | InvalidProfileError |
| `test_negative_discount_amount_raises` | `calculate_discount` | ValueError |

### 2. Parametrized Discount Matrix

```python
@pytest.mark.parametrize(
    "amount, profile, expected",
    [(1000, "boursier", 200), (1555, "boursier", 311),
     (1000, "standard", 0), (0, "boursier", 0),
     (0, "standard", 0)],
)
def test_calculate_discount_valid(amount, profile, expected):
    assert calculate_discount(amount, profile) == expected
```

### 3. Git TDD Evidence
- **Commit SHA for Failing Tests (RED):** `f584b61` — `test(cycle1): add wallet validation and parametrized discount tests`
- **Commit SHA for Passing Logic (GREEN):** `249c9f2` — `feat(cycle1): implement wallet validation and discounts`

---

## Part 3: TDD Cycle 2 — In-Memory Store & Atomic Transfers

**Tests Lead (RED):** Student B  
**Logic Implementer (GREEN):** Student C (Meeran)  

### 1. Tests Implemented and Verified for Cycle 2

| Test Function Name | Targeted Requirement | Expected Behavior |
|---|---|---|
| `test_add_and_get_wallet` | Storage & Retrieval | Store and retrieve a wallet by ID |
| `test_add_duplicate_wallet_raises` | Deduplication | Raise `DuplicateAccountError` for an existing ID |
| `test_get_unknown_wallet_raises` | Account lookup | Raise `AccountNotFoundError` for an unknown ID |
| `test_successful_transfer` | Transfer logic | Move funds accurately between accounts |
| `test_insufficient_funds_transfer` | Atomicity guarantee | Keep both balances unchanged when transfer fails |
| `test_transfer_from_unknown_account` | Sender validation | Raise `AccountNotFoundError` |
| `test_transfer_to_unknown_account` | Receiver validation | Raise `AccountNotFoundError` |

### 2. Atomic Transfer Verification

```python
def test_insufficient_funds_transfer(funded_repo):
    with pytest.raises(InsufficientFundsError):
        funded_repo.transfer("bob", "alice", 9999)

    assert funded_repo.get_wallet("alice").balance_cents == 5000
    assert funded_repo.get_wallet("bob").balance_cents == 2000
```

### 3. Git TDD Evidence
- **Commit SHA for Failing Tests (RED):** `b891e2b` — `test(cycle2): add repository fixtures and tests`
- **Commit SHA for Passing Logic (GREEN):** `c0a66b2` — `feat(cycle2): prepare wallet repository and atomic transfers` (Meeran's implementation, merged into main and verified by passing tests).
- **Integration fix:** `4147907` — `fix(cycle2): remove duplicate repository stub`

---

## Part 4: TDD Cycle 3 — External Isolation & Mocking with `monkeypatch`

**Tests Lead (RED):** Student C (Harish)  
**Logic Implementer (GREEN):** Student A  

### 1. Planned Tests for Cycle 3 (confirm after implementation)

| Test Function Name | Mock Target | Simulating Scenario |
| :--- | :--- | :--- |
| `test_notification_missing_api_key_raises` | `monkeypatch.delenv` | Missing `CAMPUSPAY_API_KEY` |
| `test_notification_success_mocked` | `monkeypatch.setattr` | Fake HTTP 200 without network |
| `test_notification_network_failure_handled` | `monkeypatch.setattr` | `requests.exceptions.ConnectionError` |
| `test_pay_with_discount_success` | Mocked post + funded repo | End-to-end payment with discount |

### 2. Network Isolation Proof
*Explain how your test proves that no real network packets were transmitted during test runs:*

> **Answer:**
> We use `monkeypatch.setattr()` to replace `requests.post` with a fake function during testing. The fake function returns a simulated HTTP 200 response or raises a simulated ConnectionError. This prevents the tests from making real HTTP requests or transmitting network packets.
>
> We also use `monkeypatch.setenv()` and `monkeypatch.delenv()` to simulate the API key being present or missing. PyTest automatically restores these changes after each test.

### 3. Git TDD Evidence
- **Commit SHA for Failing Tests (RED):** `60637aa` — `test(cycle3): add mocked notification and payment integration tests`
- **Commit SHA for Passing Logic (GREEN):** `c48e4c2` — `feat(cycle3): prepare payment service implementation` (Meeran's implementation, merged into main and verified by passing tests).

---

## Part 5: Quality Gate & Coverage Report

Paste the terminal output of:
```bash
uv run pytest --cov=src --cov-branch --cov-report=term-missing
```

```text
Name                          Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------------
src\campuspay\__init__.py         5      0      0      0   100%
src\campuspay\exceptions.py      16      0      0      0   100%
src\campuspay\repository.py      25      1      8      1    94%   32
src\campuspay\service.py         29      2      6      2    89%   44, 54
src\campuspay\wallet.py          18      0     10      0   100%
-------------------------------------------------------------------------
TOTAL                            93      3     24      3    95%

21 passed in 0.31s
```

- **Final Branch Coverage Percentage:** `94.87 %`
