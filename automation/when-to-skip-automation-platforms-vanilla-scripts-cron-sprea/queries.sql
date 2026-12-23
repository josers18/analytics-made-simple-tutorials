-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: When to Skip Automation Platforms: The Case for Vanilla Scripts, Cron, and Spreadsheets (https://analyticsmadesimple.com/tutorials/when-to-skip-automation-platforms-vanilla-scripts-cron-spreadsheets/)
-- License: MIT

CREATE TABLE inventory (
    sku          TEXT PRIMARY KEY,
    quantity     INTEGER NOT NULL,
    warehouse_id TEXT NOT NULL,
    status       TEXT NOT NULL,
    updated_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);
