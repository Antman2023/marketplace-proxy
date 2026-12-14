# Marketplace Proxy

为 Home Assistant 内置的 Marketplace 单独设置 HTTP 或 HTTPS 代理。启用后，目录请求、GitHub API 和文件下载使用独立的代理会话，其他集成继续使用原有连接。

适配版本为 **v1.1.0**，已在 Home Assistant Core **2026.12.2** 上测试。此项目基于 [ryanh7/hacs-proxy](https://github.com/ryanh7/hacs-proxy)，保留了 `hacs_proxy` 域名和原有配置字段。

## 安装与升级

1. 确认 Home Assistant 中已启用内置 Marketplace。
2. 从 [Releases](https://github.com/Antman2023/marketplace-proxy/releases) 下载 `marketplace-proxy-v1.1.0.zip` 并解压。
3. 将 `custom_components/hacs_proxy` 放入 Home Assistant 配置目录下的 `custom_components`。如果已安装旧版 HACS Proxy，先备份旧目录，再用新版替换。两个版本使用同一域名，不能并存。
4. 重启 Home Assistant。在「设置 → 设备与服务」中找到 Marketplace Proxy。首次安装时，点击「添加集成」并搜索 Marketplace Proxy。
5. 启用代理并填写包含端口的完整地址，例如 `http://proxy.example.org:8080`。请替换为 Home Assistant 可以访问的代理地址。旧版用户可直接核对已保存的设置。

## 使用说明

- 只支持 HTTP 和 HTTPS 代理。容器部署时，代理地址必须能从容器内访问。
- 代理在 Marketplace 加载后生效。首次授权、启动初期的请求和浏览器发起的请求可能仍会直连。
- 关闭代理会恢复 Marketplace 原来的连接。系统健康信息中的代理状态只表示会话已绑定，不能证明代理服务器可达。
- 该插件使用 Marketplace 和 GitHub 客户端的内部接口。升级 Home Assistant 后若出现兼容问题，请检查日志并在 [Issues](https://github.com/Antman2023/marketplace-proxy/issues) 反馈。请先移除代理地址、凭据及其他私人信息。

## English

Marketplace Proxy provides a dedicated HTTP(S) proxy for the built-in Home Assistant Marketplace catalog, GitHub API and downloads. Tested with Home Assistant Core 2026.12.2.

Download the release ZIP and copy `custom_components/hacs_proxy` into your configuration directory under `custom_components`. Back up and replace any existing HACS Proxy folder. Restart Home Assistant, then add or configure **Marketplace Proxy** in **Settings → Devices & services**. Enter a reachable proxy URL including the port. Existing settings are reused.

The proxy attaches after Marketplace loads. Initial authorization and early startup requests may bypass it. The integration depends on internal APIs that may change in future releases.
