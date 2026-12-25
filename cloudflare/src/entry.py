import os
import uuid
from unittest.mock import patch

from js import Object
from workers import asgi, import_from_javascript

# Loading Apprise's plugins takes seconds of CPU time, so it has to happen before the deploy-time snapshot.
# AppriseAsset draws a random class-level ID on import, which Workers forbids at that stage.
with patch("uuid.uuid4", return_value=uuid.UUID(int=0)):
    import apprise
apprise.Apprise().add("json://localhost")

from heimdallr.shared.config import config  # noqa: E402
from main import app  # noqa: E402

_config_loaded = False


def _load_config() -> None:
    global _config_loaded
    if _config_loaded:
        return
    for key, value in Object.entries(import_from_javascript("cloudflare:workers").env):
        if isinstance(value, str):
            os.environ[key] = value
    apprise.AppriseAsset._uid = str(uuid.uuid4())
    config.load()
    _config_loaded = True


class Default(asgi.entrypoint(app)):
    async def fetch(self, request):
        # Module-level state is snapshotted at deploy time, so secrets read there would stay stale after an update.
        _load_config()
        return await super().fetch(request)
