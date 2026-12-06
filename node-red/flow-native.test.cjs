const assert = require("node:assert/strict");
const { once } = require("node:events");
const { createRequire } = require("node:module");
const { before, after, test } = require("node:test");
const helper = require("node-red-node-test-helper");
const nock = require("nock");
const flow = require("./flow.json");

const runtimeRequire = createRequire(require.resolve("node-red"));
const coreRootRequire = createRequire(runtimeRequire.resolve("@node-red/nodes/package.json"));
const functionNode = coreRootRequire("./core/function/10-function.js");
const httpNode = coreRootRequire("./core/network/21-httprequest.js");
const injectNode = coreRootRequire("./core/common/20-inject.js");
const catchNode = coreRootRequire("./core/common/25-catch.js");
const jobId = "5f08bede-d94c-4b79-8933-43d86a322ce9";
const taskPath = `/v1/tasks/${jobId}`;

helper.init(require.resolve("node-red"));
before(async () => {
    nock.disableNetConnect();
    nock.enableNetConnect("127.0.0.1");
    process.env.GIKY_API_KEY = "synthetic-fixture-only";
    await new Promise((resolve) => helper.startServer(resolve));
    const testFlow = flow.map((node) => node.id === "giky-result" ? { id: node.id, z: node.z, type: "helper" } : node);
    await helper.load([functionNode, httpNode, injectNode, catchNode], testFlow);
});
after(async () => {
    await helper.unload();
    await new Promise((resolve) => helper.stopServer(resolve));
    nock.cleanAll();
    nock.enableNetConnect();
    delete process.env.GIKY_API_KEY;
});

async function dispatch(payload) {
    const output = once(helper.getNode("giky-result"), "input", { signal: AbortSignal.timeout(5000) });
    helper.getNode("giky-request").receive({ payload });
    return (await output)[0];
}
function provider() {
    return nock("https://gikyapi.com", { reqheaders: { authorization: "Bearer synthetic-fixture-only" } }).get(taskPath);
}
test("rejects an invalid task UUID before any network request", async () => {
    const { payload } = await dispatch("not-a-task-id");
    assert.equal(payload.error, "invalid_task_id");
});
test("calls read-only GET, maps state, and never forwards private response fields or headers", async () => {
    const request = provider().reply(200, { id: jobId, status: "succeeded", prompt: "synthetic confidential prompt", output_url: "https://example.invalid/sample" });
    const result = await dispatch(jobId);
    assert.equal(JSON.stringify(result.payload), JSON.stringify({ taskId: jobId, state: "succeeded", decision: "ready_for_review", error: null }));
    assert.equal(result.headers, undefined);
    assert.equal(result.url, undefined);
    assert(request.isDone());
});
test("routes manual review independently from an unfinished job", async () => {
    const request = provider().reply(200, { id: jobId, status: "needs_review" });
    assert.equal((await dispatch(jobId)).payload.decision, "manual_check");
    assert(request.isDone());
});
test("handles rate limits without sending another request", async () => {
    const request = provider().reply(429, { reason: "synthetic rate limit" });
    assert.equal((await dispatch(jobId)).payload.error, "rate_limited");
    assert(request.isDone());
});
test("fails safely if the response contains a different task ID", async () => {
    const request = provider().reply(200, { id: "00000000-0000-0000-0000-000000000000", status: "succeeded" });
    assert.equal((await dispatch(jobId)).payload.error, "invalid_response");
    assert(request.isDone());
});
test("never follows a redirect using the bearer credential", async () => {
    const redirect = provider().reply(302, "", { location: "https://example.invalid/private-route" });
    assert.equal((await dispatch(jobId)).payload.error, "request_failed");
    assert(redirect.isDone());
});
