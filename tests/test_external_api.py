from unittest.mock import patch

from src.external_api import convert_data


def test_convert_data_rub(rub):
    assert convert_data(rub) == 31957.58


@patch("requests.get")
def test_convert_data_usd(mock, usd):
    mock.return_value.status_code = 200
    mock.return_value.json.return_value = {"result": 123}
    assert convert_data(usd) == 123.0
