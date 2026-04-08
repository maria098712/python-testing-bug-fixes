 Python Testing Bug Fixes

This repository contains real-world Python bug fixes focused on improving test reliability, debugging failures, and writing better test cases using pytest and FastAPI.

---

## Problem

Several API tests were failing due to:

- Duplicate test function names
- Weak test validation
- Potential network-related issues

---

##  Root Cause

- Python overrides duplicate function names, causing tests to be skipped silently
- Tests were not properly validating API responses
- Lack of assertions reduced test effectiveness

---

##  Fixes Implemented

- Renamed duplicate test functions
- Added strong assertions for response validation
- Improved test structure and readability

---

##  Technologies Used

- Python
- Pytest
- FastAPI
- HTTPX (AsyncClient)

---

##  Key Learnings

- Importance of unique test naming
- Writing meaningful assertions
- Debugging async API test cases
- Building reliable and maintainable tests

---

##  Future Improvements

- Add mocking for external dependencies
- Increase test coverage
- Add edge case testing
