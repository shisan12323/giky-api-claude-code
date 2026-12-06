# Giky API Media Price Review for Langflow

The LFX extension provides **Review Media Unit Price** for a saved [Giky API](https://gikyapi.com/) public catalog JSON snapshot. It does not contact the live catalog or start any generation. Use it in a Langflow flow to inspect the catalog prices for one selected model, operation, and billing unit before an approval step.

## Install

Install the publisher's wheel from Releases into the same Python environment as LFX 1.13.5, and restart Langflow. Find **Giky Media Review** in the component list. You can also use the official `lfx extension validate` command on the package source.

## Evaluate a saved catalog

Connect a Data object containing a saved response from the [public catalog](https://gikyapi.com/api/catalog) and supply a model slug, operation, billing unit, and USD unit-price ceiling. For example, use `text-to-video`, `second`, and `0.10`. Results are `no_match`, `over_ceiling`, `review_conditions`, or `within_unit_ceiling`. Multiple matching rows, conditional prices, and input-image fees require review even when a base amount is within the ceiling.

The output retains the matching price rows so downstream reviewers can inspect resolution, duration, fees and conditions. A catalog price check only compares the selected billing unit against the ceiling. It does not estimate total job cost or make an authorization decision.
