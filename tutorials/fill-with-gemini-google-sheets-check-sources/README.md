# How to check the web sources Gemini cites when it fills your Google Sheet

> Companion code for [How to check the web sources Gemini cites when it fills your Google Sheet](https://analyticsmadesimple.com/tutorials/fill-with-gemini-google-sheets-check-sources/) on Analytics Made Simple.

## Files

- [`snippet_1.txt`](./snippet_1.txt)
- [`snippet_2.txt`](./snippet_2.txt)

## How to run

Paste each line or block where the post says to.

## How to fill a column with the AI function

Here is a typical formula for the supplier example, with the company name in column A. In plain words: the text in quotes is the instruction Gemini follows, and `A2` tells it which company that row is about. When you copy the formula down, `A2` becomes `A3`, `A4` and so on, so every row asks the same question about its own company. The "City name only" part keeps the answers short and consistent, which makes them easier to check and sort.

```text
=AI("Headquarters city of this company. City name only.", A2)
```

A few details from the [help page](https://support.google.com/docs/answer/15877199) (checked October 29, 2026) that matter in practice:

## A worked example: 200 suppliers

Then count your result with two simple formulas, so the number you report is not a guess. The first counts the rows in the Matches column (column E in the layout above) marked Yes; the second counts every row you have marked at all, matched or not. Divide the first by the second for your match rate.

```text
=COUNTIF(E2:E201, "Yes")      checked rows that matched
=COUNTA(E2:E201)              rows checked so far
```

Report it plainly with the file: "Headquarters cities filled by Gemini from web sources; 30 random rows checked against sources, 29 matched; directory-sourced rows checked individually." That one sentence tells your manager exactly how far to trust the column.

---

Full explanation: [How to check the web sources Gemini cites when it fills your Google Sheet](https://analyticsmadesimple.com/tutorials/fill-with-gemini-google-sheets-check-sources/)
