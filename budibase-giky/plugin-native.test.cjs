const assert = require("node:assert/strict");
const { mock, test } = require("node:test");
const { integration: Connector } = require("./dist/plugin.min.js");
const task = "5f08bede-d94c-4b79-8933-43d86a322ce9";
const cursor = "00000000-0000-0000-0000-000000000000";
const fixture = { id: task, status: "succeeded", prompt: "synthetic private", output_url: "https://example.invalid/object" };

function mockResponse(data, status = 200) {
    return mock.method(globalThis, "fetch", async () => new Response(JSON.stringify(data), { status }));
}
test.afterEach(() => mock.restoreAll());
test("queries a single task and returns only allowed fields", async () => {
    const fetch = mockResponse(fixture);
    assert.deepEqual(await new Connector({ apiKey: "synthetic" }).getTask({ taskId: task }), [{ taskId: task, state: "succeeded" }]);
    const [url, options] = fetch.mock.calls[0].arguments;
    assert.equal(String(url), `https://gikyapi.com/v1/tasks/${task}`);
    assert.equal(options.method, "GET");
    assert.equal(options.redirect, "error");
    assert.equal(options.headers.Authorization, "Bearer synthetic");
});
test("passes validated pagination and returns the next cursor", async () => {
    const fetch = mockResponse({ data: [fixture], next_cursor: cursor });
    assert.deepEqual(await new Connector({ apiKey: "synthetic" }).listTasks({ limit: "3", before: cursor }), [{ taskId: task, state: "succeeded", nextCursor: cursor }]);
    assert.equal(fetch.mock.calls[0].arguments[0].search, `?limit=3&before=${cursor}`);
});
test("connection test reads one page", async () => {
    const fetch = mockResponse({ data: [], next_cursor: null });
    assert.deepEqual(await new Connector({ apiKey: "synthetic" }).testConnection(), { connected: true });
    assert.equal(fetch.mock.calls[0].arguments[0].search, "?limit=1");
});
test("invalid IDs, limit and missing keys never reach the network", async () => {
    const fetch = mockResponse({});
    await assert.rejects(() => new Connector({ apiKey: "synthetic" }).getTask({ taskId: "invalid" }), /UUID/);
    await assert.rejects(() => new Connector({ apiKey: "synthetic" }).listTasks({ limit: 150 }), /between 1 and 100/);
    await assert.rejects(() => new Connector().getTask({ taskId: task }), /Enter a Giky API key/);
    assert.equal(fetch.mock.callCount(), 0);
});
test("keeps private error details out of rate limit messages and does not retry", async () => {
    const fetch = mockResponse({ error: "synthetic internal reason" }, 429);
    await assert.rejects(() => new Connector({ apiKey: "synthetic" }).getTask({ taskId: task }), /^Error: Giky API rate limit reached$/);
    assert.equal(fetch.mock.callCount(), 1);
});
test("rejects a mismatching task UUID", async () => {
    mockResponse({ ...fixture, id: cursor });
    await assert.rejects(() => new Connector({ apiKey: "synthetic" }).getTask({ taskId: task }), /did not match/);
});
