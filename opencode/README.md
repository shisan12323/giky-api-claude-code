# Giky API skills and MCP setup for OpenCode 2

The [publisher's catalog](../plugins/giky-api/skills/index.json) makes the same 20 [Giky API](https://gikyapi.com/) planning skills available in OpenCode 2, without copying the skills into a separate project. They cover image and video planning, format variations, per-model quotes, and approval before running a paid generation request.

Copy the entries from [opencode.example.json](opencode.example.json) into your project OpenCode configuration. Keep any existing configuration keys. The `skills` URL loads the catalog over HTTPS. The optional Giky MCP entry is disabled by default, so loading the skills does not connect to Giky or start a job.

To connect separately, see the [Giky MCP documentation](https://gikyapi.com/docs/mcp/) for the hosted endpoint, authentication, model pricing and approval. When you choose to enable it, change the example's `disabled` flag to `false`. Keep credentials in your environment or your configured secret store.

OpenCode 2.4.5 loaded all 20 workflows by HTTP in an isolated project and returned their source bodies. Its native MCP status API confirmed the entry stayed disabled. See the [native validation run](https://github.com/shisan12323/giky-api-claude-code/actions/runs/47599740247). The test did not open an agent session, connect the hosted MCP endpoint, or generate media.
