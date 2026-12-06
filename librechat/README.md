# Giky API Visual Workflows for LibreChat

This deployment plugin adds 20 established [Giky API](https://gikyapi.com/) workflow Skills to a self-hosted LibreChat instance. Use them to plan a product-image set, prepare a set of campaign variants, or check which inputs a short-video model requires. The plugin also declares the Giky API Streamable HTTP MCP endpoint.

## Installation

Use a LibreChat version with experimental Agent Plugins support. The configuration was checked against the validators from LibreChat v0.8.9.

1. Extract the release ZIP. Move its `giky-api-visual-workflows` directory directly under your instance's `DEPLOYMENT_PLUGINS_DIR` directory. That defaults to `./plugin` relative to the LibreChat project.
2. Give the server read access to the plugin directory and restart LibreChat. Look for the plugin registration in the startup logs.
3. Enable the relevant Skills and Giky API tools for an agent with access to them. Start with the catalog discovery tools `list_models` and `get_model`.

The bundle installs zero hooks and declares no secrets. It submits no work on startup. For credentialed task tools, use an administrator-approved LibreChat MCP connection with user-specific authorization and follow the [Giky API MCP connection guide](https://gikyapi.com/docs/mcp/). Check current schema and pricing before starting a job. Giky generation uses prepaid credits.

For a synthetic check, ask the agent to outline a six-image product listing and show the model inputs and cost assumptions for one white-background product image. Review the plan and stop before job submission. Allow repeated requests only according to the API's documented idempotency behavior.

The release checks use LibreChat's manifest, MCP, and Skill-frontmatter validators and compare the archived files byte for byte. They do not start the full LibreChat service or connect to the live MCP endpoint.
