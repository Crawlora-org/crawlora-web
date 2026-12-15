import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class WebClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-web-js/0.1.0" });
    this["capabilities"] = (...args) => this.request("web-capabilities", ...args);
    this["crawl"] = (...args) => this.request("web-crawl", ...args);
    this["crawlStatus"] = (...args) => this.request("web-crawl-status", ...args);
    this["crawlCancel"] = (...args) => this.request("web-crawl-cancel", ...args);
    this["crawlResults"] = (...args) => this.request("web-crawl-results", ...args);
    this["map"] = (...args) => this.request("web-map", ...args);
    this["scrape"] = (...args) => this.request("web-scrape", ...args);
    this["search"] = (...args) => this.request("web-search", ...args);
    this["techstack"] = (...args) => this.request("web-techstack", ...args);
  }
}

export { WebClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default WebClient;

export * from "./workflows.js";
