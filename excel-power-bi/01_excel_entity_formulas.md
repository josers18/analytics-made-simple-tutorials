# How to build your own data types in Excel with ENTITY and dot functions

> Companion code for [How to build your own data types in Excel with ENTITY and dot functions](https://analyticsmadesimple.com/tutorials/excel-entity-dot-functions-build-data-types/) on Analytics Made Simple.

## Files
- [`01_excel_entity_formulas.txt`](./01_excel_entity_formulas.txt)

## How to run

Paste one formula at a time into a cell in an Excel build that has ENTITY. The cell references must match your own sheet.

## How do you build one by hand?

`ENTITY` takes the text to show in the cell, then pairs of field names and values. Microsoft's own example builds a record for a dog:

```text
=ENTITY("Dog", "Name","Bailey", "Age",3, "Favorite treats",{"Biscuits","Pig ears","Frozen bones"})
```

The cell shows "Dog", and in another cell `=A2.Name` returns Bailey and `=A2.Age` returns 3. The treats field holds a list, so `=A2.[Favorite treats]` spills three cells down. Field names with spaces go in square brackets.

For a customer, the same pattern looks like this, with the values coming from cells instead of typed text:

```text
=ENTITY(A2, "Region",B2, "Currency",C2, "Owner",D2, "Credit limit",E2)
```

If your field names sit in one range and the values in another, you can pass the two ranges instead of writing every pair. They must be the same shape, or Excel returns `#VALUE!`:

```text
=ENTITY(B2, A2:A4, B2:B4)
```

## How do you turn a whole table into entities?

You rarely want to type `ENTITY` once per customer. The faster route is a new table reference, `[#Entities]`, which returns one entity per row of an Excel table. Format your customer list as a table (Home, Format as Table), name it `Customers`, and type this in an empty cell on another sheet:

```text
=Customers[#Entities]
```

The result spills down, one cell per customer. Microsoft's page on [structured references](https://support.microsoft.com/excel/using-structured-references-with-excel-tables), checked December 20, 2026, explains the rules: the first column becomes the text each cell shows, every column (including the first) becomes a field named after its header, and number formats come along. The entities update when the table changes. Rows hidden by a filter are included, and the totals row is not.

To pull one customer instead of all of them, combine it with `XLOOKUP`:

```text
=XLOOKUP("Northwind Traders", Customers[Customer], Customers[#Entities])
```

Now `=B2.Owner` in your summary returns that customer's owner, and `=B2.[Credit limit]` returns the limit. If you only want some columns as fields, name them: `=Customers[[#Entities],[Customer]:[Owner]]` keeps the fields from Customer through Owner.

## How do you read and change fields?

Dot functions chain, so you can change a field and the display text in one formula. Here is Microsoft's own example of a chain:

```text
=A2.SetFields("Team","Research").SetEntityText("Ada Lovelace")
```

The `.HasField()` function is useful with `FILTER`. If only some customers have a Discount field, this returns just those:

```text
=FILTER(A2#, A2#.HasField("Discount"))
```

## What FORMATNUMBER does

`FORMATNUMBER` gives a number its own display format that travels with it, while it stays a number. That is the difference from the older `TEXT` function, which turns 1234.5 into the text "$1,234.50" that `SUM` then ignores. According to the [FORMATNUMBER page](https://support.microsoft.com/en-us/excel/functions/formatnumber-function), checked December 20, 2026, the result is still a number, so totals and comparisons work.

```text
=FORMATNUMBER(1234.5, "$#,##0.00")      shows $1,234.50 and is still a number
=TEXT(1234.5, "$#,##0.00")              shows $1,234.50 but is text, so SUM skips it
```

Two catches from the same page: the format only shows in cells formatted as General, and any arithmetic drops it, so `=A2+1` returns a plain number. Put `FORMATNUMBER` around the final result, not the inputs.

---

Full explanation: [How to build your own data types in Excel with ENTITY and dot functions](https://analyticsmadesimple.com/tutorials/excel-entity-dot-functions-build-data-types/)
