# Giky API visual workflows for Kiro

Install this Power to use 20 [Giky API](https://gikyapi.com/) skills in product photography, visual review, motion studies, and campaign video planning. For example, start with a synthetic brief for a 10-second product demo and use the skills to prepare a storyboard, compare model requirements, and capture a spending approval before any rendering work.

## Install

Clone this repository, enter the checkout directory, and run the following with Kiro CLI 3.8.2 or a compatible version:

```sh
kiro-cli powers install "$PWD/plugins/giky-api"
kiro-cli powers list
```

The package declares the hosted Giky API endpoint. Review the [MCP documentation](https://gikyapi.com/docs/mcp/) and your permissions before opening a session that uses it. A live session can require Kiro access. Generation requires Giky API access and may consume credits. If catalog discovery is unavailable, check the connection and authentication before trying billable tools.

The [verification run](https://github.com/shisan12323/giky-api-claude-code/actions/runs/47602333134) ran Kiro's native installer, found the installed Power, matched all 20 skill files, and checked its MCP configuration. The test stopped before chat and did not connect to the hosted endpoint. This Power is distributed directly by the publisher.
