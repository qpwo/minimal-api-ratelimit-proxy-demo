# Rate Limit Proxy Demo

This is a minimal demonstration of how to use zuplo.com to add rate limits to APIs that do not support per-key limits.

```bash
brew install ngrok
ngrok http 43421 # terminal tab 1
python logserver.py secret_hsdfnkjgnirnueh # terminal tab 2
```

- https://portal.zuplo.com
- Click Api Management, Empty Project
    - Open routes.oas.json and replace contents with ./routes.oas.json
    - Open policies.json and replace contents with ./policies.json
    - They are both in the left sidebar.
    - Nothing happens until you click save. then it redeploys.
- Go to Settings > Environment Variables and add these two
    - LOGSERVER_URL: ngrok url
    - REAL_SECRET_KEY: secret_hsdfnkjgnirnueh
- Go to Services (plug icon) > API Key Consumers > (configure default bucket) > create a key for bob
    - copy deployment url from top right. example: https://....d2.zuplo.dev
- Copy Bob's Key and your Zuplo URL below
- `python spammer.py https://....d2.zuplo.dev zpka_...`
- The first few requests go through then spammer gets blocked!
