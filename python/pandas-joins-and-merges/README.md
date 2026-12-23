# Joins and merges in plain English

> Companion code for [Joins and merges in plain English](https://analyticsmadesimple.com/tutorials/pandas-joins-and-merges/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)
- [`example_5.py`](./example_5.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Worked example: customers and orders

We will build tiny tables you can type from memory. That is intentional, because small data makes join behavior obvious while big data hides the same bugs under impressive file sizes.

```python
import pandas as pd

customers = pd.DataFrame(
    {
        "customer_id": [1, 2, 3, 4],
        "name": ["Ada", "Ben", "Cara", "Dee"],
        "segment": ["Pro", "Pro", "Free", "Pro"],
    }
)

orders = pd.DataFrame(
    {
        "order_id": [101, 102, 103, 104, 105],
        "customer_id": [1, 1, 2, 2, 9],
        "amount": [40.0, 15.0, 22.0, 30.0, 99.0],
    }
)

print("customers", len(customers))
print("orders", len(orders))
```

Keep these facts in your head before any merge:

## Inner merge: only successful matches

Keep these facts in your head before any merge:

```python
inner = pd.merge(customers, orders, how="inner", on="customer_id")
print(inner)
print("rows", len(inner))
```

You should get 4 rows, which are the two orders for customer 1 and the two orders for customer 2. Customers 3 and 4 drop out, and so does order 105. An inner merge is the strict club where both sides must show up with a matching key.

## Left merge: keep every customer

You should get 4 rows, which are the two orders for customer 1 and the two orders for customer 2. Customers 3 and 4 drop out, and so does order 105. An inner merge is the strict club where both sides must show up with a matching key.

```python
left = pd.merge(customers, orders, how="left", on="customer_id")
print(left)
print("rows", len(left))
```

You should get 6 rows: four order lines for customers 1 and 2, plus customers 3 and 4 with nulls in the order columns. That is the classic “customer list with optional order facts” pattern. Notice that what one row means has changed, because customers who ordered more than once no longer have a single row.

## Outer merge: find the orphans

You should get 6 rows: four order lines for customers 1 and 2, plus customers 3 and 4 with nulls in the order columns. That is the classic “customer list with optional order facts” pattern. Notice that what one row means has changed, because customers who ordered more than once no longer have a single row.

```python
outer = pd.merge(customers, orders, how="outer", on="customer_id", indicator=True)
print(outer)
print(outer["_merge"].value_counts())
```

`indicator=True` adds a column that labels each row as `both`, `left_only`, or `right_only`. For reconciliation work that column is gold, since `right_only` is your orphan order 105 and `left_only` is customers 3 and 4. Filtering on those labels is how you build a Monday morning data quality checklist without a full platform project.

## Row count checks before and after

Professional merge habits are boring, and they save careers. Use a short checklist every time two tables touch:

```python
def merge_with_checks(left, right, **kwargs):
    left_n = len(left)
    right_n = len(right)
    left_key = kwargs.get("on") or kwargs.get("left_on")
    print(f"left rows={left_n}, right rows={right_n}")
    print(f"left key nulls={left[left_key].isna().sum() if isinstance(left_key, str) else 'check manually'}")

    out = pd.merge(left, right, **kwargs)
    print(f"result rows={len(out)}")

    if kwargs.get("how", "inner") == "left" and isinstance(left_key, str):
        # One-to-many can grow; never shrink below left unique keys without reason
        print(f"left unique keys={left[left_key].nunique()}")
        print(f"result unique keys={out[left_key].nunique()}")
    return out

matched = merge_with_checks(
    customers,
    orders,
    how="left",
    on="customer_id",
    validate="one_to_many",  # fails if keys are not as assumed
)
```

**Example:**

---

Full explanation: [Joins and merges in plain English](https://analyticsmadesimple.com/tutorials/pandas-joins-and-merges/)
