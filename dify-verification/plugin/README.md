# Giky API Media Catalog for Dify

Add this publisher-provided package to review [Giky API](https://gikyapi.com/) model data before choosing a media operation. The two tools use one public, anonymous catalog read each and never start a media generation task.

- **List Models** takes an image or video operation and returns up to twenty available models with the original matching price rows.
- **Get Model** takes a model slug from the first tool and returns published parameter metadata and pricing for that model.

## Install and use

In a local Dify workspace that allows manual package installation, select **Install from Local Package** and choose the `.difypkg` from this repository's Releases. Add the tools to a workflow and select an operation or supply a model slug. The Dify host needs HTTPS access to `gikyapi.com`. No Giky API key is needed for these tools.

The package points to the public catalog only. If it reports HTTP 403 or 429, review workspace egress or wait before retrying. Published amounts retain their original units, resolutions and conditions.

See the [public API documentation](https://gikyapi.com/docs/) and [privacy details](PRIVACY.md). This package is an independent publisher release. Dify Marketplace submission and Dify Cloud or Community Edition installation have not been verified.
