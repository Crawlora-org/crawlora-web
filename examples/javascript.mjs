import { WebClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WebClient({ apiKey });

  const capabilities = await client.capabilities({  });
  console.log("capabilities", capabilities);
  const search = await client.search({ request: {"q": "Python language documentation", "limit": 3} });
  console.log("search", search);
