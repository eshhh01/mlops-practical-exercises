# Q19 - Heat-wave API key authentication

The Flask endpoint `/heatwave` requires the `X-API-Key` header. Start the
server from the repository root after setting a non-empty key:

```powershell
$env:HEATWAVE_API_KEY = "replace-with-a-private-local-key"
python questions\q19_heatwave_api_key_auth\app.py
```

In another terminal, demonstrate unauthorized and authorized requests:

```powershell
curl.exe -i http://127.0.0.1:5000/heatwave
curl.exe -i -H "X-API-Key: replace-with-a-private-local-key" http://127.0.0.1:5000/heatwave
```

The responses are `401 Unauthorized` and `200 OK`, respectively. Keep real
keys out of source control. Automated checks can run with:

```powershell
python -m pytest questions\q19_heatwave_api_key_auth\test_api.py -v
```
