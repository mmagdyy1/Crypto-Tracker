import requests

def test_crypto_api_response():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "bitcoin",
        "vs_currencies": "usd"
    }
    response = requests.get(url, params=params)
    
    
    assert response.status_code == 200
    
    
    data = response.json()
    assert "bitcoin" in data
    assert "usd" in data["bitcoin"]