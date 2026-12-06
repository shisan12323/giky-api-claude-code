# Giky API visual workflows for Mistral Vibe

This publisher plugin makes the same 20 [Giky API](https://gikyapi.com/) visual workflow skills available in Mistral Vibe. The skills cover planning and reviewing product images, creative variations, motion studies, and short campaign videos. The plugin also declares the existing hosted Giky API MCP endpoint.

## Install

Clone this repository and copy `plugins/giky-api` into your Vibe plugin directory as `giky-api-visual-workflows`. The default location is `~/.vibe/plugins/`. In Vibe, run `/reload-plugins` and check the list with `/plugins`. Use your own Vibe environment, API access and any authentication described in the [Giky MCP docs](https://gikyapi.com/docs/mcp/).

The skills guide the user through catalog discovery and approval. Generation, when explicitly requested, can use Giky API credits. A Vibe session may also use your configured model provider. Inspect the generated tool arguments and applicable fees before authorizing a generation request.

Vibe 3.2.1's native plugin inspector and resolver loaded the 20 skill files and one MCP configuration without starting a Vibe session, making an MCP connection, or using a provider. See the [validation run](https://github.com/shisan12323/giky-api-claude-code/actions/runs/47601684971). This is a publisher-hosted plugin. The hosted MCP connection and any Mistral directory review are separate.
