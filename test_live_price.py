from unittest.mock import Mock, patch

import pytest
import requests
from streamlit.testing.v1 import AppTest
from streamlit import cache_data


@pytest.mark.parametrize("response", [requests.Timeout(), {}, {"bitcoin": {"usd": "unknown"}}, {"bitcoin": {"usd": 1234}}])
def test_live_quote_does_not_block_history(response):
    cache_data.clear()
    reply = Mock()
    reply.json.return_value = response
    with patch("requests.get", return_value=reply,
               side_effect=response if isinstance(response, Exception) else None) as get:
        page = AppTest.from_file("streamlit_app.py").run(timeout=60)
    assert not page.exception
    assert get.call_args.kwargs["timeout"] > 0
    assert any("Last 100 Days" in item.value for item in page.subheader)
    if response == {"bitcoin": {"usd": 1234}}:
        assert any("$1,234.00" in item.value for item in page.markdown)
    else:
        assert any(item.value == "Live price unavailable" for item in page.caption)
