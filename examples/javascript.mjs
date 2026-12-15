import { CBSSportsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CBSSportsClient({ apiKey });

  const news = await client.news({  });
  console.log("news", news);
  const sections = await client.sections({  });
  console.log("sections", sections);
