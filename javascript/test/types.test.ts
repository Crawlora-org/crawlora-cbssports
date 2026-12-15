import { CBSSportsClient } from "../src/index.js";

const client = new CBSSportsClient({ apiKey: "test-key" });
void client.article({"url": "sample"});
void client.request("cbssports-article", {"url": "sample"});
const streamResponse: Promise<Response> = client.request("cbssports-article", {"url": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("cbssports-article", {"url": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.article({"url": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("cbssports-article", {"url": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("cbssports-article", {"url": "sample"}, { responseType: "text" });
void rawText;


void client.author();
void client.request("cbssports-author");
// @ts-expect-error The selected operation requires its documented params.
void client.article();
