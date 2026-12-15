# schlen-assets

Schlen Terminal 的版本化运行时资产仓库。APK 只携带 native 可执行/库与 App 代码；大型运行时资产通过 GitHub Releases 按需下载，并在 [`MANIFEST.json`](MANIFEST.json) 中声明 SHA256、大小、许可证、来源与安装目标喵。

## 当前资产集

- `assetSetVersion`: `2026.12.15-assets.1`
- Release tag: `assets-v1`
- Manifest: [`MANIFEST.json`](MANIFEST.json)
- Schema: [`schema/asset-manifest.schema.json`](schema/asset-manifest.schema.json)
- 第三方声明: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)

| Group | 内容 | 运行时 |
|---|---|---|
| `qemu-guest` | `vmlinuz-virt`、`initramfs-virt`、`alpine-root.qcow2`、`config-virt` | QEMU TCG |
| `qemu-guest-extras` | Alpine minirootfs、`modloop-virt` | QEMU TCG / 维护 |
| `agent-packages` | FreeHand、OpenCode、Grok Build 共享包与 manifest | PRoot / QEMU TCG |
| `openssh-offline` | Alpine 3.25 openssh 离线 APK 闭包（17 包） | PRoot |

## 生成与发布

```powershell
python tools/generate_manifest.py --root G:\project\schlen-repos\schlen-assets-staging --out MANIFEST.json --release-tag assets-v1 --asset-set-version 2026.12.15-assets.1
gh release create assets-v1 --repo BR-get/schlen-assets --title "Schlen Assets 2026.12.15" --notes-file RELEASE_NOTES.md <staging files...>
```

下载 URL 规则：

```text
https://github.com/BR-get/schlen-assets/releases/download/assets-v1/<fileName>
```

App 侧下载器会缓存到应用私有 `files/asset-store/<groupId>/<fileName>`，下载使用 `.part` 断点续传，完成后按 `sha256` 校验并原子替换喵。

## 许可证

资产保留各自上游许可证；汇总说明见 `THIRD_PARTY_NOTICES.md`，常见许可证全文位于 `LICENSES/` 喵。
