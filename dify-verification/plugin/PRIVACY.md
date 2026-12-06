# Privacy

The plugin reads the fixed public URL `https://gikyapi.com/api/catalog` once per tool invocation. The request sends no API key, prompt, model slug, uploaded file, output URL, or user identifier. Filtering occurs inside Dify after the response is received.

Giky API receives ordinary network request metadata from the Dify host. The plugin does not retain catalog contents, user inputs, or credentials. Dify may retain the tool invocation and result according to your workspace settings. This plugin cannot create or control media jobs.
