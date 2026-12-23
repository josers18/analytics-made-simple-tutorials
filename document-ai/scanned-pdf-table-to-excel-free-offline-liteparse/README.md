# How to copy a table from a scanned PDF into Excel for free, without uploading the file

> Companion code for [How to copy a table from a scanned PDF into Excel for free, without uploading the file](https://analyticsmadesimple.com/tutorials/scanned-pdf-table-to-excel-free-offline-liteparse/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## How do you turn the scan into a table?

Install the program once, download the better reader once, and then run one command per file. Here are the three commands, in order:

```bash
pip install liteparse
lit models pull ocria-nano
lit parse statement.pdf --format markdown -o table.md
```

After the download, it works without the internet. We blocked the program's network access and ran it again, and it read the same page and returned the same table. That is the useful part for supplier prices, payroll or medical bills: the document stays with you.

Output shown in the post:

```text
| Item | Qty | Unit price | Amount |
|---|---|---|---|
| Printer paper A4, box | 24 | 31.50 | 756.00 |
| Toner cartridge, black | 6 | 78.90 | 473.40 |
| Ballpoint pens, pack of 50 | 18 | 12.75 | 229.50 |
```

## What about long files or a whole folder?

Read only the pages you need, and check each table on its own. A 60-page report may hold one table you care about, and reading the rest only gives you more text to dig through. Add the page numbers to the same command:

```bash
lit parse report.pdf --target-pages "12-13" --format markdown -o table.md
lit batch-parse scans tables --format markdown
```

The first line reads pages 12 and 13 only. The second reads every file in a folder called `scans` and puts one result for each file into a folder called `tables`. We tried both forms on small files and they worked as expected.

---

Full explanation: [How to copy a table from a scanned PDF into Excel for free, without uploading the file](https://analyticsmadesimple.com/tutorials/scanned-pdf-table-to-excel-free-offline-liteparse/)
