# TP 3 — Student Team Report: TDD Relay & CampusPay

**Course:** Engineering Tools — Session 3 (CM3)  
**Institution:** EPITA — School of Engineering and Computer Science  
**Instructor:** Ismail Lachheb  

---

## 👥 Team Information

| Role | Student Full Name | EPITA Login | GitHub Username | Assigned Lead Responsibility |
| :--- | :--- | :--- | :--- | :--- |
| **Student A** | Meeran Sheriff | [Confirm login] | `@Sheriff-29` | Cycle 1 Tests (RED) & Cycle 3 Logic (GREEN) |
| **Student B** | Harish [Confirm surname] | [Confirm login] | [Confirm username] | Cycle 2 Tests (RED) & Cycle 1 Logic (GREEN) |
| **Student C (shared)** | Meeran and Harish | Same as above | Same as above | Cycle 3 Tests (RED) & Cycle 2 Logic (GREEN) |

- **Team / Group ID:** `[Confirm DSA GROUP 2]`
- **Team GitHub Repository:** `https://github.com/Sheriff-29/campuspay`

**Workflow note:** Two members share the three roles. Meeran prepared repository and service implementations on separate branches before Harish wrote their tests; integration and verification are pending. This is an adapted relay, not strict test-first development for cycles 2 and 3. The starter was reconstructed and a completed ZIP was available as a reference; confirm permitted reuse with the instructor. Initial setup commit: `d2789a3`.

---

## Part 1: Scaffolding, PyTest Setup & Fixture Architecture

### 1. PyTest Fixture Lifecycle (`yield` vs `return`)
*Explain why your `empty_repo` fixture in `conftest.py` uses `yield` instead of a plain `return`. Describe what happens before the `yield`, during test execution, and after the `yield`:*

> **Answer:**
> The planned function-scoped fixture creates a fresh WalletRepository before yield, supplies it to the test at yield, and calls clear() after the test during teardown. Unlike a plain return, yield allows cleanup code to run after the test. Confirm this matches the final fixture.

### 2. State Isolation & Flaky Tests
*Why is state isolation between tests critical? What would happen if `empty_repo` were scoped as `scope="session"` and tests mutated the same dictionary without cleanup?*

> **Answer:**
> A fresh repository prevents balances and account IDs from leaking between tests. A session-scoped shared dictionary without cleanup could retain mutations, cause duplicate accounts and make outcomes depend on execution order.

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
*Paste the code snippet of your `@pytest.mark.parametrize` test:*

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
- **Commit SHA for Failing Tests (RED):** `f58db61` — `test(cycle1): add wallet validation and parametrized discount tests` (observed: 9 failed, 1 passed in 0.87s)
- **Commit SHA for Passing Logic (GREEN):** `[commit_sha]` — *Commit message: `feat(cycle1): ...`*

---

## Part 3: TDD Cycle 2 — In-Memory Store & Atomic Transfers

**Tests Lead (RED):** Student B  
**Logic Implementer (GREEN):** Student C (Meeran)  

### 1. Planned Tests for Cycle 2 (confirm after implementation)

| Test Function Name | Targeted Requirement | Expected Behavior |
| :--- | :--- | :--- |
| `test_add_and_get_wallet` | Storage & Retrieval | Store and retrieve wallet by ID |
| `test_add_duplicate_wallet_raises` | Deduplication | `DuplicateAccountError` on existing ID |
| `test_transfer_success` | Transfer logic | Funds moved accurately between accounts |
| `test_transfer_insufficient_funds_leaves_balances_untouched` | Atomicity guarantee | State unchanged on transfer failure |

### 2. Atomic Transfer Verification
*Paste the code of your test proving that no funds were deducted when a transfer failed:*

```python
# Paste your test here
```

### 3. Git TDD Evidence
- **Commit SHA for Failing Tests (RED):** `[commit_sha]` — *Commit message: `test(cycle2): ...`*
- **Commit SHA for Passing Logic (GREEN):** [Pending verified integration SHA]. Prepared implementation: `c0a66b2` (not yet verified GREEN).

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
> The planned tests replace requests.post with a local fake using monkeypatch.setattr, so the real HTTP function is not invoked on that path. monkeypatch.setenv and delenv control the API key; a fake can return HTTP 200 or raise ConnectionError. Verify all notification paths are mocked in the final suite before claiming network isolation.

### 3. Git TDD Evidence
- **Commit SHA for Failing Tests (RED):** `[commit_sha]` — *Commit message: `test(cycle3): ...`*
- **Commit SHA for Passing Logic (GREEN):** [Pending verified integration SHA]. Prepared implementation: `c48e4c2` (not yet verified GREEN).

---

## Part 5: Quality Gate & Coverage Report

Paste the terminal output of:
```bash
uv run pytest --cov=src --cov-branch --cov-report=term-missing
```

```text
# Paste terminal coverage report output here
```

- **Final Branch Coverage Percentage:** `____ %`
