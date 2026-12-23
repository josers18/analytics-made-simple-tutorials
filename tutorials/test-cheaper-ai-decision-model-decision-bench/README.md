# How to test whether a cheaper AI decision model is good enough for your team

> Companion code for [How to test whether a cheaper AI decision model is good enough for your team](https://analyticsmadesimple.com/tutorials/test-cheaper-ai-decision-model-decision-bench/) on Analytics Made Simple.

## Files

- [`snippet.txt`](./snippet.txt)

## How to run

Paste each line or block where the post says to.

## Score it with three formulas

You need three numbers per model. Accuracy is how often it was right. The handled share is how much of the work it could take on its own if you only let it act when it is very sure. The cost is what 1,000 decisions would cost at your usual email length. These formulas work in Excel and Google Sheets, assuming 300 cases in rows 2 to 301 and the columns above.

```text
Columns: A case, B right answer, C model's answer, D model's confidence (0 to 1)

E2 (copy down):          =IF(C2=B2, 1, 0)                      1 if right, 0 if wrong

Accuracy:                =AVERAGE(E2:E301)
Margin of error (95%):   =1.96*SQRT(G2*(1-G2)/COUNT(E2:E301))    G2 holds the accuracy

Handled share at 0.9:    =COUNTIF(D2:D301, ">=0.9")/COUNT(D2:D301)
Accuracy when handled:   =AVERAGEIFS(E2:E301, D2:D301, ">=0.9")
Wrong among handled:     =COUNTIFS(D2:D301, ">=0.9", E2:E301, 0)

Cost per 1,000:          =price_per_million_tokens * average_tokens_per_case / 1000
```

The margin of error formula is the standard rough one for a share. With 300 cases and accuracy near 90%, it comes out around 3.4 points either way, so two models whose accuracy is two points apart are not clearly different. If the gap you care about is smaller than the margin, test more cases before you decide.

---

Full explanation: [How to test whether a cheaper AI decision model is good enough for your team](https://analyticsmadesimple.com/tutorials/test-cheaper-ai-decision-model-decision-bench/)
