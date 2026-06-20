# Data Cleaning Log

## Project
Supply Chain Analytics

---

### Cleaning Step 1

Action:
- Created a working copy of the raw dataset.

Reason:
- Preserve the original raw data.

---

### Cleaning Step 2

Action:
- Removed `Product Description`.

Reason:
- 100% missing values.
- No analytical value.

---

### Cleaning Step 3

Action:
- Removed `Order Customer Id`.

Reason:
- Duplicate of `Customer Id`.

---

### Cleaning Step 4

Action:
- Removed `Product Category Id`.

Reason:
- Duplicate of `Category Id`.

---

### Cleaning Step 5

Action:
- Removed `Order Item Product Price`.

Reason:
- Duplicate of `Product Price`.

---

### Cleaning Step 6

Action:
- Converted:
  - `order date (DateOrders)`
  - `shipping date (DateOrders)`

Reason:
- Enable time-series analysis and date calculations.