<h1>使用 Cloudflare Workers 部署</h1>

# Step 1. 准备环境

安装 [uv](https://docs.astral.sh/uv/) 和 [Node.js](https://nodejs.org/)，然后克隆仓库并登录 Cloudflare：

```bash
git clone https://github.com/LeslieLeung/heimdallr.git
cd heimdallr/cloudflare
uv run pywrangler login
```

> 构建时会执行 `cp` 命令，Windows 用户请使用 WSL。

# Step 2. 部署

```bash
uv run pywrangler deploy
```

部署完成后会输出形如 `https://heimdallr.<你的子域>.workers.dev` 的访问地址。

# Step 3. 设置环境变量

参考 [示例](../../.env.example) 在 `cloudflare` 目录下创建 `.env`，然后批量导入为 Secret：

```bash
uv run pywrangler secret bulk .env
```

也可以在 Cloudflare 控制台的【Settings】-【Variables and Secrets】中逐个添加。具体配置项见 [配置文档](../Config.md)。

> Workers 免费版最多支持 64 个环境变量，每个请求的 CPU 时间上限为 10 毫秒，而一次推送实测约需 50~80 毫秒，稳定使用建议选择付费版。详见 [Workers 限制](https://developers.cloudflare.com/workers/platform/limits/)。

> `ntfy.sh` 按 IP 限制每日消息数，而 Workers 的出口 IP 由众多用户共享，可能提示超出配额，建议使用自建的 ntfy 服务。

至此，基于 Cloudflare Workers 的部署已经完成。使用方式详见 [接口文档](../Api.md)。

# 更新

```bash
git pull
uv run pywrangler deploy
```

已设置的环境变量会保留。

# 本地调试

```bash
uv run pywrangler dev
```

本地运行时会读取 `cloudflare` 目录下的 `.env`。
