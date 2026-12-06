"use strict";

const schema = require("./schema.json");
const UUID = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;
const STATES = new Set(["queued", "submitting", "running", "succeeded", "failed", "needs_review"]);
const HTTP_ERRORS = new Map([
    [401, "The Giky API key was rejected"],
    [403, "Your Giky API key cannot access this resource"],
    [404, "Giky API task was not found"],
    [429, "Giky API rate limit reached"]
]);

function taskId(value) {
    if (typeof value !== "string" || !UUID.test(value.trim())) {
        throw new Error("Enter a valid Giky task UUID");
    }
    return value.trim().toLowerCase();
}

function project(task) {
    if (!task || !STATES.has(task.status)) {
        throw new Error("Giky API returned an invalid task status");
    }
    return { taskId: taskId(task.id), state: task.status };
}

class GikyMediaReview {
    constructor(config = {}) {
        this.apiKey = typeof config.apiKey === "string" ? config.apiKey.trim() : "";
    }

    async request(path) {
        if (!this.apiKey) {
            throw new Error("Enter a Giky API key in the datasource settings");
        }
        let response;
        try {
            response = await fetch(new URL(path, "https://gikyapi.com"), {
                method: "GET",
                headers: { Authorization: `Bearer ${this.apiKey}`, Accept: "application/json" },
                redirect: "error",
                signal: AbortSignal.timeout(8000)
            });
        } catch {
            throw new Error("Could not connect to Giky API");
        }
        if (!response.ok) {
            throw new Error(HTTP_ERRORS.get(response.status) || "Giky API status lookup failed");
        }
        try {
            return await response.json();
        } catch {
            throw new Error("Giky API returned an invalid response");
        }
    }

    async testConnection() {
        try {
            await this.listTasks({ limit: 1 });
            return { connected: true };
        } catch (error) {
            return { connected: false, error: error.message };
        }
    }

    async getTask({ taskId: requested } = {}) {
        const expected = taskId(requested);
        const row = project(await this.request(`/v1/tasks/${expected}`));
        if (row.taskId !== expected) {
            throw new Error("The returned Giky task did not match the requested UUID");
        }
        return [row];
    }

    async listTasks({ limit, before } = {}) {
        const maximum = limit === undefined || limit === "" ? 20 : Number(limit);
        if (!Number.isInteger(maximum) || maximum < 1 || maximum > 100) {
            throw new Error("List limit must be an integer between 1 and 100");
        }
        const query = new URLSearchParams({ limit: String(maximum) });
        if (before) {
            query.set("before", taskId(before));
        }
        const page = await this.request(`/v1/tasks?${query}`);
        if (!page || !Array.isArray(page.data)) {
            throw new Error("Giky API returned an invalid task list");
        }
        const nextCursor = page.next_cursor == null ? null : taskId(page.next_cursor);
        return page.data.map((task) => ({ ...project(task), nextCursor }));
    }
}

module.exports = { integration: GikyMediaReview, schema };
