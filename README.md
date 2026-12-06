# Giky API for Claude Code

Plan creative work for ecommerce, paid social, landing pages, campaigns and product launches. This publisher-hosted marketplace includes one plugin with 20 planning skills and the hosted [Giky API](https://gikyapi.com/) MCP connection. It is distributed from this repository.

## Install in Codex CLI

```sh
codex plugin marketplace add shisan12323/giky-api-claude-code --ref main
codex plugin add giky-api@giky-api-codex-tools
```

This uses Giky API’s publisher-hosted marketplace. The compatible Codex CLI install was tested against this public repository. No Codex chat session or hosted MCP call was run during installation verification.

## Install in Claude Code

```sh
claude plugin marketplace add shisan12323/giky-api-claude-code
claude plugin install giky-api@giky-api-tools
```

Open a new Claude Code session to use the installed tools and skills. The plug-in points to `https://gikyapi.com/mcp` using Streamable HTTP. Catalog tool calls are public. Task access requires an authorized account connection or a caller-owned key as described in the [MCP setup guide](https://gikyapi.com/docs/mcp/). Never put credentials in a prompt or commit. The separate [REST API](https://gikyapi.com/docs/) takes a Giky API bearer key.

## Install in GitHub Copilot CLI

```sh
copilot plugin marketplace add shisan12323/giky-api-claude-code
copilot plugin install giky-api@giky-api-copilot-tools
```

This publisher-hosted marketplace uses the same 20 skills and MCP configuration. The CLI installation was verified from the public Git repository without opening a model session.

## Use cases and billing

Ask for a quote-only workflow such as reviewing a product-image animation brief. The planning skills specify inputs and review criteria and advise matching the catalog price row to the actual operation, resolution, duration, and model parameters. If the MCP endpoint is unavailable, use the [public model catalog](https://gikyapi.com/api/catalog) and keep any unverified price or capability explicit. Generation spends prepaid credits. Review the exact inputs and charge and explicitly approve any generation step yourself. The plugin contains no hooks or bundled install-time scripts. The catalog and task API have independent authentication and availability.

## Bundled skills

- [`giky-b2b-explainer-motion`](plugins/giky-api/skills/giky-b2b-explainer-motion/SKILL.md)
- [`giky-brand-original-illustration`](plugins/giky-api/skills/giky-brand-original-illustration/SKILL.md)
- [`giky-brand-template-adaptation`](plugins/giky-api/skills/giky-brand-template-adaptation/SKILL.md)
- [`giky-campaign-key-visual-parallax`](plugins/giky-api/skills/giky-campaign-key-visual-parallax/SKILL.md)
- [`giky-catalog-detail-motion`](plugins/giky-api/skills/giky-catalog-detail-motion/SKILL.md)
- [`giky-category-banner`](plugins/giky-api/skills/giky-category-banner/SKILL.md)
- [`giky-event-motion-backdrop`](plugins/giky-api/skills/giky-event-motion-backdrop/SKILL.md)
- [`giky-game-store-atmosphere`](plugins/giky-api/skills/giky-game-store-atmosphere/SKILL.md)
- [`giky-landing-hero`](plugins/giky-api/skills/giky-landing-hero/SKILL.md)
- [`giky-listing-variants`](plugins/giky-api/skills/giky-listing-variants/SKILL.md)
- [`giky-marketplace-seasonal`](plugins/giky-api/skills/giky-marketplace-seasonal/SKILL.md)
- [`giky-paid-social-concepts`](plugins/giky-api/skills/giky-paid-social-concepts/SKILL.md)
- [`giky-pdp-image-animation`](plugins/giky-api/skills/giky-pdp-image-animation/SKILL.md)
- [`giky-pitch-storyboard-keyframes`](plugins/giky-api/skills/giky-pitch-storyboard-keyframes/SKILL.md)
- [`giky-product-launch-reveal`](plugins/giky-api/skills/giky-product-launch-reveal/SKILL.md)
- [`giky-product-photo-prop-cleanup`](plugins/giky-api/skills/giky-product-photo-prop-cleanup/SKILL.md)
- [`giky-real-estate-render-motion`](plugins/giky-api/skills/giky-real-estate-render-motion/SKILL.md)
- [`giky-restaurant-social-loop`](plugins/giky-api/skills/giky-restaurant-social-loop/SKILL.md)
- [`giky-sku-lifestyle`](plugins/giky-api/skills/giky-sku-lifestyle/SKILL.md)
- [`giky-social-static-to-motion`](plugins/giky-api/skills/giky-social-static-to-motion/SKILL.md)
