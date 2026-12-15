import { WebClient } from "../src/index.js";

const client = new WebClient({ apiKey: "test-key" });
void client.crawlStatus({"job_id": "sample"});
void client.request("web-crawl-status", {"job_id": "sample"});
const streamResponse: Promise<Response> = client.request("web-crawl-status", {"job_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("web-crawl-status", {"job_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.crawlStatus({"job_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("web-crawl-status", {"job_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("web-crawl-status", {"job_id": "sample"}, { responseType: "text" });
void rawText;


void client.capabilities();
void client.request("web-capabilities");
// @ts-expect-error The selected operation requires its documented params.
void client.crawlStatus();
