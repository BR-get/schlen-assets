# Schlen Assets — 2026.12.16 (`assets-v2`)

新增 Console-only Winlator Windows Runtime 资产组，assetSetVersion `2026.12.16-assets.2`喵。

- `winlator-runtime`：`rootfs.tzst`（Wine 10.10 glibc AArch64 RootFS）、`box64-0.4.4.tzst`、`container_pattern.tzst`、`common_dlls.json`、`default.box64rc`、`env_vars.json`喵。
- 原有 `qemu-guest`、`qemu-guest-extras`、`agent-packages`、`openssh-offline` 的 artifact URL 继续指向 `assets-v1`，无需重复下载喵。
- `MANIFEST.json` 更新为 5 个资产组 / 35 个 artifact，附 SHA256 与许可证/来源喵。
- 许可证与来源见 `THIRD_PARTY_NOTICES.md` 与 `LICENSES/`喵。
