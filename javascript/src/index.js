import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CBSSportsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-cbssports-js/0.1.0" });
    this["article"] = (...args) => this.request("cbssports-article", ...args);
    this["author"] = (...args) => this.request("cbssports-author", ...args);
    this["headlines"] = (...args) => this.request("cbssports-headlines", ...args);
    this["news"] = (...args) => this.request("cbssports-news", ...args);
    this["sections"] = (...args) => this.request("cbssports-sections", ...args);
  }
}

export { CBSSportsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CBSSportsClient;
