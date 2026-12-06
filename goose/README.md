# Giky API media model review recipe for Goose

Use [giky-model-review.yaml](giky-model-review.yaml) to review [Giky API](https://gikyapi.com/) media model parameters and published pricing before a human decides whether to proceed. The recipe lists only the public `list_models` and `get_model` MCP tools and does not include task, shell, file, or generation tools.

Validate the file without using a model, key, or the remote Giky endpoint:

```sh
goose recipe validate giky-model-review.yaml
```

If you choose to use it in a Goose session, provide a model slug from the [catalog](https://gikyapi.com/api/catalog) and the intended operation:

```sh
goose run --recipe giky-model-review.yaml --params model_slug=YOUR_MODEL_SLUG --params media_operation=text-to-video
```

A live Goose run uses your configured model provider and may incur its own charges. The Giky tools allowed by this recipe are read-only. The output keeps original price conditions and flags cases that need human clarification. It does not approve an expenditure.

Goose CLI 1.61.1 accepted this recipe in the official validator. See the [validation run](https://github.com/shisan12323/giky-api-claude-code/actions/runs/47601562756). This publisher file has not been submitted to a Goose directory, and we did not run a Goose session or connect to the hosted MCP endpoint during validation.
