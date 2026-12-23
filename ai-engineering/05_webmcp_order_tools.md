# What is WebMCP? How a new browser feature lets AI agents use websites

> Companion code for [What is WebMCP? How a new browser feature lets AI agents use websites](https://analyticsmadesimple.com/tutorials/what-is-webmcp-ai-agents-website-tools/) on Analytics Made Simple.

## Files
- [`05_webmcp_order_tools.js`](./05_webmcp_order_tools.js)

## How to run

Load it on a test page with `<script type="module" src="05_webmcp_order_tools.js"></script>`. It does nothing in a browser without WebMCP support.

## How a website offers a tool

Here is a complete example for a demo order page. It registers one tool that looks up an order's shipping status, and it logs a line whenever an agent starts the tool. The first line checks that the browser supports WebMCP, so the page still works normally in browsers that do not.

```javascript
// order-tools.js, loaded with <script type="module" src="order-tools.js">
// A demo lookup. On a real site, call your own order API here.
const orders = { "A-1042": "Shipped on October 20", "A-1043": "Packing" };

if (document.modelContext?.registerTool) {
  // Count every time an agent starts one of this page's tools.
  document.modelContext.addEventListener("toolactivated", (event) => {
    console.log("Agent started tool:", event.toolName);
  });

  await document.modelContext.registerTool({
    name: "get_order_status",
    title: "Check order status",
    description: "Look up the shipping status of one order by its order number.",
    inputSchema: {
      type: "object",
      properties: {
        orderNumber: { type: "string", description: "Order number, like A-1042" }
      },
      required: ["orderNumber"]
    },
    annotations: { readOnlyHint: true },
    async execute({ orderNumber }) {
      return orders[orderNumber] ?? "No order with that number";
    }
  });
}
```

We ran this exact code in Chrome 155 on October 22, 2026, with WebMCP switched on for testing. The browser listed one tool, `get_order_status`, marked read-only. Calling it with `A-1042` returned `Shipped on October 20`, and calling it with an order number that does not exist returned `No order with that number`. The order list in the code is sample data; on a real site the `execute` function would call the shop's own order system, with the same sign-in checks the page already uses.

---

Full explanation: [What is WebMCP? How a new browser feature lets AI agents use websites](https://analyticsmadesimple.com/tutorials/what-is-webmcp-ai-agents-website-tools/)
