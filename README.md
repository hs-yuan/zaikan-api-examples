# zaikan-api-examples

Minimal, zero-bloat examples for calling the **[zaikan.design](https://zaikan.design)** REST API (`https://api.zaikan.design/v1`) from Python, Node.js, and cURL.

- **API Keys & Console**: [zaikan.design/agent](https://zaikan.design/agent)
- **Live Agent & REST Docs (no auth)**: [api.zaikan.design/mcp/docs](https://api.zaikan.design/mcp/docs)
- **MCP setup & client configs**: `zaikan-mcp`
- **Chinese README**: [README.zh-CN.md](./README.zh-CN.md)

## Quick start

1. Create an account at [zaikan.design](https://zaikan.design) and generate an API key at [zaikan.design/agent](https://zaikan.design/agent).
2. Start with a free **Test (`im_test_...`)** key to verify your script without spending credits.
3. Export your key:

```bash
export ZAIKAN_API_KEY="im_test_YOUR_API_KEY"
```

## Examples

| File | Runtime | What it does |
| --- | --- | --- |
| [`python/generate_image.py`](./python/generate_image.py) | Python 3 + `requests` | Submits an image generation task and polls until `succeeded`, `failed`, or `refunded` |
| [`python/quote_video.py`](./python/quote_video.py) | Python 3 + `requests` | Requests an upfront credit quote for a video task (no charge) |
| [`node/generate-image.mjs`](./node/generate-image.mjs) | Node.js 22+ (built-in `fetch`) | Zero-dependency image generation + polling example |
| [`curl/examples.sh`](./curl/examples.sh) | bash + `curl` | Lists public models and estimates task credits |

### Run

```bash
# Public model catalog + quote (cURL)
bash curl/examples.sh

# Node.js (zero dependencies)
node node/generate-image.mjs

# Python
pip install requests
python python/quote_video.py
python python/generate_image.py
```

## Pricing

- Pay as you go, no monthly subscription. Purchased credits never expire.
- USD: `$1 = 400 credits` (from `$5` one-time via Creem) · CNY: `¥1 = 100 credits`.
- Failed or timed-out tasks refund credits automatically.
- Signed result download links (`/v1/files/{assetId}?token=...`) stay valid for **5 minutes**.

## License

MIT License — see [LICENSE](./LICENSE).
