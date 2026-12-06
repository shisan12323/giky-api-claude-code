from dify_plugin import ToolProvider


class GikyCatalogProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        return None
