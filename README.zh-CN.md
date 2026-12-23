# zaikan-api-examples

**[再看（zaikan.design）](https://zaikan.design)** REST API（`https://api.zaikan.design/v1`）极简调用示例，涵盖 Python、Node.js（零依赖）和 cURL。

- **密钥管理**：[zaikan.design/agent](https://zaikan.design/agent)
- **在线免鉴权文档**：[api.zaikan.design/mcp/docs](https://api.zaikan.design/mcp/docs)
- **MCP 接入文档与客户端配置**：`zaikan-mcp`
- **English README**: [README.md](./README.md)

## 快速开始

1. 在 [zaikan.design](https://zaikan.design) 注册登录，前往 [zaikan.design/agent](https://zaikan.design/agent) 创建密钥。
2. 建议先用免费 **测试密钥（`im_test_...`）** 跑通脚本（返回模拟结果，不扣点），确认无误后再换 `im_live_...`。
3. 设置环境变量：

```bash
export ZAIKAN_API_KEY="im_test_你的测试密钥"
```

## 示例列表

| 文件 | 环境 | 说明 |
| --- | --- | --- |
| [`python/generate_image.py`](./python/generate_image.py) | Python 3 + `requests` | 创建生图任务并轮询直到结束 |
| [`python/quote_video.py`](./python/quote_video.py) | Python 3 + `requests` | 查询视频生成报价（不扣点） |
| [`node/generate-image.mjs`](./node/generate-image.mjs) | Node.js 22+（内置 `fetch`） | 零依赖生图 + 轮询示例 |
| [`curl/examples.sh`](./curl/examples.sh) | bash + `curl` | 拉取公开模型目录并询价 |

## 注意事项

- 按用量付费，无月费订阅，充值点数永久有效，失败自动退点。
- 结果签名下载链接有效期 **5 分钟**，请及时保存文件。
- 不要将真实 API Key 提交到公开仓库或放进 URL 查询参数。

## 许可

[MIT License](./LICENSE)
