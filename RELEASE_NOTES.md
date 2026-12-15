# Schlen Assets — 2026.12.16 (`assets-v3`)

新增 ST 内嵌版 Winlator Windows Runtime 资产组，assetSetVersion `2026.12.16-assets.3`喵。

- `winlator-runtime-st`：6 个 artifact（`rootfs-st.tzst`、`box64-0.4.4-st.tzst`、`container_pattern.tzst`、`common_dlls.json`、`default.box64rc`、`env_vars.json`）喵。
- `rootfs-st.tzst` 与 `box64-0.4.4-st.tzst` 的 ELF PT_INTERP 已通过 `patchelf 0.19.3` 改写为 ST 包路径 `/data/data/top.schlen.terminal/files/rootfs/lib/ld-linux-aarch64.so.1`喵。
- 原有资产组 URL 保持 `assets-v1` / `assets-v2`，无需重复下载喵。
- `MANIFEST.json` 更新为 6 个资产组 / 41 个 artifact喵。
