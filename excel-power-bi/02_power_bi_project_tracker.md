# How to build a project tracker in Power BI with the new Gantt chart and trend cards

> Companion code for [How to build a project tracker in Power BI with the new Gantt chart and trend cards](https://analyticsmadesimple.com/tutorials/power-bi-gantt-chart-project-tracker-trend-cards/) on Analytics Made Simple.

## Files
- [`02_project_tracker_measures.dax`](./02_project_tracker_measures.dax)

## How to run

In Power BI Desktop, create each measure with **New measure** and paste one at a time. You need `Tasks` and `History` tables with the column names used here.

## How do you build the Gantt chart?

The first two measures give each bar its start and its end:

```dax
Start date = MIN ( Tasks[Start] )

End date =
IF (
    MIN ( Tasks[Start] ) = MAX ( Tasks[End] ),
    BLANK (),
    MAX ( Tasks[End] )
)
```

When the start and the end are the same day, the second formula returns nothing. That is on purpose, because a row with no end date is drawn as a marker and not as a bar. Microsoft's [setup guide](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-gantt-create), updated November 17, 2026, uses the same trick in its sample.

## How do you get a progress number you can trust?

This measure does the weighting. It multiplies each task's share done by its length in days, adds those up, and divides by the total number of days:

```dax
Progress =
DIVIDE (
    SUMX ( Tasks, Tasks[Done] * ( DATEDIFF ( Tasks[Start], Tasks[End], DAY ) + 1 ) ),
    SUMX ( Tasks, DATEDIFF ( Tasks[Start], Tasks[End], DAY ) + 1 )
)
```

Microsoft's sample uses the plain average, and its [setup guide](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-gantt-create), updated November 17, 2026, says so openly. Whichever you choose, write it under the chart in a few words, such as "weighted by task length," so that nobody has to guess.

## How do you add the cards with a trend?

Put a measure on the card, then add a date to the box called **Trend axis (Preview)**. You do not need to switch anything on for this one, according to Microsoft's [card page](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-card), checked December 21, 2026.

```dax
Latest progress =
VAR LastWeek = MAX ( History[Week] )
RETURN
    CALCULATE ( MAX ( History[Progress] ), History[Week] = LastWeek )

Late tasks =
COUNTROWS (
    FILTER ( Tasks, Tasks[End] < TODAY () && Tasks[Done] < 1 )
) + 0
```

In the example, the log runs 7%, 22%, 41% and 56%. On February 5 one task is late: painting should have ended on February 3 and is 80% done. The card tells you that something needs attention, and the timeline shows which task it is.

---

Full explanation: [How to build a project tracker in Power BI with the new Gantt chart and trend cards](https://analyticsmadesimple.com/tutorials/power-bi-gantt-chart-project-tracker-trend-cards/)
