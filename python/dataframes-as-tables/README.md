# Pandas DataFrames explained: rows, columns, and column types

> Companion code for [Pandas DataFrames explained: rows, columns, and column types](https://analyticsmadesimple.com/tutorials/dataframes-as-tables/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)
- [`example_3.py`](./example_3.py)
- [`example_4.py`](./example_4.py)
- [`example_5.py`](./example_5.py)
- [`hello_orders.csv`](./hello_orders.csv) (practice data)
- [`hello_orders_messy_headers.csv`](./hello_orders_messy_headers.csv) (practice data)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Load a CSV the way professionals start

Most analytics sessions in Python begin by reading a file. Use the sample file from the setup post or any tidy CSV of your own.

```python
import pandas as pd

orders = pd.read_csv("hello_orders.csv")

print(orders.head())
print("shape:", orders.shape)
print("columns:", orders.columns.tolist())
```

**Example output:**

## Data types: the quiet rulebook

A dtype (short for data type) describes what kind of value a column holds, such as a whole number, a decimal, text, true or false, or a date. Types decide whether `sum` makes sense, whether a join key matches, and whether “2024-01-01” is treated as a date or as a pile of text.

```python
print(orders.dtypes)
print(orders.info())
```

The call `info()` works like a quick medical chart. It lists the column names, how many values are filled in, the types, and the memory used. If a revenue column shows up as `object`, which usually means text, because of a stray dollar sign or comma, the sums will misbehave. A later post goes deep on converting types and handling missing values, so for now just train your eyes to glance at the types after every load, before you trust a total.

## Worked example: inspect, then tidy names

This is a full inspection pattern you can reuse at work:

```python
import pandas as pd

path = "hello_orders_messy_headers.csv"
orders = pd.read_csv(path)

print("=== head ===")
print(orders.head())

print("=== shape ===")
print(orders.shape)

print("=== columns ===")
print(orders.columns.tolist())

print("=== dtypes ===")
print(orders.dtypes)

print("=== info ===")
orders.info()

orders = orders.rename(
    columns={
        "Order ID": "order_id",
        "Region Name": "region",
        "Revenue USD": "revenue_usd",
    }
)

print("=== after rename ===")
print(orders.head())
print(orders.dtypes)
```

You should see five rows, three columns, whole-number revenue if the file is clean, and friendly snake_case names afterward. If `Revenue USD` was imported as text, `info()` will show it. Do not average a text column and then blame pandas. Fix the type, which a later post covers, or fix the export.

## Series versus DataFrame, without the confusion

New learners lose time wondering why a method has disappeared. Very often they are holding a Series when they thought they were holding a DataFrame.

```python
col = orders["revenue_usd"]          # Series
tab = orders[["revenue_usd"]]        # DataFrame with one column
print(type(col), type(tab))
print(col.mean())
print(tab.mean())  # still works; result shape differs
```

A Series is closer to the result of selecting one SQL column, and a DataFrame is closer to a whole table. Many operations exist on both, but the selection rules differ, and some table helpers expect two dimensions. When an error message mentions Series, check whether you used single brackets by accident.

## Peek at values without drowning

Beyond `head`, a few cheap peeks help you learn how a table behaves before you transform it.

```python
print(orders.tail(3))          # last rows; useful for time-sorted files
print(orders.sample(3, random_state=1))  # random peek; set seed for reuse
print(orders["region"].value_counts())   # category frequencies
print(orders["revenue_usd"].describe())      # numeric summary
```

The call `value_counts` answers the quick question of what is in a column. If you expected three regions and see twelve spellings of East, you have found a cleaning job early. Running `describe` on a numeric column gives the count, average, smallest and largest values, and quartiles. It is not a full statistical report but a flashlight.

---

Full explanation: [Pandas DataFrames explained: rows, columns, and column types](https://analyticsmadesimple.com/tutorials/dataframes-as-tables/)
