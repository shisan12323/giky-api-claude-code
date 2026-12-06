# Giky API visual workflows for Kimi Code

Use this plugin's 20 [Giky API](https://gikyapi.com/) skills to plan, price-check, and review product photography, creative variations, motion studies, and short campaign videos. For example, give a skill a synthetic brief such as “three studio images for a new bottle label, capped at one paid generation attempt.” The skills help prepare a model shortlist and approval checkpoint before generation.

## Install

Clone this repository. In Kimi Code 2.9.0 or a compatible version, install the local `plugins/giky-api` folder using its absolute path, then reload:

```
/plugins install /absolute/path/to/giky-api-claude-code/plugins/giky-api
/reload
/plugins list
```

The `giky-catalog` remote is disabled by default. Review the [MCP documentation](https://gikyapi.com/docs/mcp/) before enabling it. A live session can require your own Kimi account and model access. Generation requires Giky API access and can consume credits. If a live catalog request fails, check authentication, endpoint availability, and listed pricing before approving any billable action.

The [verification run](https://github.com/shisan12323/giky-api-claude-code/actions/runs/47602265544) used Kimi Code 2.9.0's native plugin manager to install and reload all 20 skills and verify the disabled remote persisted. The interactive TUI and hosted MCP connection were outside the test scope. This package is distributed directly by the publisher.
