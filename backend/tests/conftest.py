"""The old AI Breach routes are switched off in the app. Three old test files still
exercise that code, so an engineer can review it. Only there is the switch lifted."""
import pytest

OLD = {"test_appendix_p", "test_embed_layer", "test_realtime_analyzer"}


@pytest.fixture(autouse=True)
def _lift_switch_for_old_tests(request):
    if request.module.__name__.rsplit(".", 1)[-1] not in OLD:
        yield
        return
    from api.routes.ai_breach import _switched_off
    from main import app
    app.dependency_overrides[_switched_off] = lambda: None
    yield
    app.dependency_overrides.pop(_switched_off, None)
