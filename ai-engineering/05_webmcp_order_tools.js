// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: What is WebMCP? How a new browser feature lets AI agents use websites (https://analyticsmadesimple.com/tutorials/what-is-webmcp-ai-agents-website-tools/)
// License: MIT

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
