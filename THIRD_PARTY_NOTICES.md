# Third-Party Notices — schlen-assets

本仓库的 Release 资产保留各自上游许可证与版权声明；本文件按资产组汇总许可证标识、来源与分发形态喵。

## 1. 资产组总表

| 资产组 | 版本 | 许可 | 来源 | 说明 |
|---|---|---|---|---|
| `qemu-guest` | `2026.12.15-assets.1` | 多许可（Alpine 各包；内核 `GPL-2.0-only`；已导出 85 个已安装包 / 27 种许可表达式，见 `ALPINE_GUEST_PACKAGES.md`） | https://alpinelinux.org/ | Alpine 3.25 AArch64 guest 内核、initramfs 与 4 GB 根盘 |
| `qemu-guest-extras` | `2026.12.15-assets.1` | 多许可（Alpine 各包） | https://alpinelinux.org/ | Alpine 3.25 minirootfs 与 linux-virt modloop |
| `agent-packages` | `2026.12.15-assets.1` | FreeHand MIT；OpenCode MIT；Grok Build Apache-2.0；包内 `licenses/` | 见下表 | aarch64 musl Alpine 共享 Agent 包 |
| `openssh-offline` | `alpine-3.25` | 逐包许可见下表 | Alpine v3.25 `main` aarch64 | Alpine openssh 离线安装包闭包（17 包） |
| `winlator-runtime` | `winlator-11.3.0-box64-0.4.4` | Winlator LGPL-2.1；Wine LGPL-2.1-or-later；Box64 MIT；glibc/补丁逐文件核对 | `BR-get/winlator` + `BR-get/winlator-app` + ptitSeb/box64 | Console-only Windows Runtime 资产（assets-v2） |
| `winlator-runtime-st` | `winlator-11.3.0-st-box64-0.4.4` | 同上 | 同上 | ST 内嵌版（assets-v3）：rootfs-st.tzst / box64-0.4.4-st.tzst 的 ELF 解释器已由 patchelf 0.19.3 改写为 `/data/data/top.schlen.terminal/files/rootfs/lib/ld-linux-aarch64.so.1` |

## 2. Agent 共享包

| 组件 | 版本 | 许可 | 来源 | 源码/固定版本 |
|---|---|---|---|---|
| FreeHand | `0.1.5` | MIT | https://github.com/microsoft/FreeHand | source tarball（commit 字段待固定） |
| OpenCode | `2.5.1` | MIT | https://github.com/anomalyco/opencode | commit `216c0dd36820fe4b43cb978fe9ae2ad36192d111` |
| Grok Build | `1.0.45` | Apache-2.0 | https://github.com/xai-org/grok-build | commit `2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8` |

包内 `licenses/` 目录已核对存在并随 tar.zst 分发喵：

- FreeHand：`licenses/FreeHand-LICENSE`、`licenses/FreeHand-THIRD_PARTY_NOTICES.md`；上游 `v0.1.5` tag 对应 commit `50ffa8842478ff61982d1b2b543fe8486412566c`，构建源包 `freehand-main.zip` SHA256 `e533766c822e279bd0e57641665950f751fbfb619104f919249abd31fe357138`，manifest 已固定该 commit 与 tag喵。
- OpenCode：`licenses/OpenCode-LICENSE`（MIT）喵。
- Grok Build：`licenses/GrokBuild-LICENSE`、`licenses/GrokBuild-THIRD-PARTY-NOTICES`喵。

## 3. Alpine openssh 离线 APK（17 包）

Alpine 包声明的许可标识如下（来自各 APK 的 `.PKGINFO`）：

| 包 | 许可标识 | 来源 |
|---|---|---|
| `bash-5.3.9-r2.apk` | `GPL-3.0-or-later` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/bash |
| `bash-binsh-5.3.9-r2.apk` | `GPL-3.0-or-later` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/bash |
| `busybox-1.38.0-r9.apk` | `GPL-2.0-only` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/busybox |
| `libcrypto3-3.5.10-r0.apk` | `Apache-2.0` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssl |
| `libedit-20260512.3.1-r0.apk` | `BSD-3-Clause` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/libedit |
| `libncursesw-6.6_p20261114-r0.apk` | `X11` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/ncurses |
| `musl-1.2.6-r7.apk` | `MIT` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/musl |
| `ncurses-terminfo-base-6.6_p20261114-r0.apk` | `X11` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/ncurses |
| `openssh-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-client-common-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-client-default-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-keygen-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-server-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-server-common-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `openssh-sftp-server-10.6_p2-r0.apk` | `SSH-OpenSSH` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/openssh |
| `readline-8.3.3-r1.apk` | `GPL-3.0-or-later` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/readline |
| `zlib-1.4-r0.apk` | `Zlib` | https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/zlib |

`SSH-OpenSSH` 为 OpenSSH 自定义许可文本，见 [OpenSSH LICENCE](https://github.com/openssh/openssh-portable/blob/master/LICENCE)；其余常见许可证全文见 `LICENSES/` 喵。

## 4. Winlator Windows Runtime 资产（assets-v2）

`winlator-runtime` 组基于 Winlator `v11.3.0` 与 `BR-get/winlator-app` 的 Console-only 裁剪分支：

| 文件 | 来源/版本 | 许可 | 源码/说明 |
|---|---|---|---|
| `rootfs.tzst` | Winlator v11.3.0 RootFS（Wine 10.10，glibc AArch64 + Termux Pacman glibc patches） | Wine `LGPL-2.1-or-later`；glibc 与补丁 `LGPL-2.1-or-later`/`GPL` 等，逐文件核对中 | https://github.com/BR-get/winlator ; https://www.winehq.org/ ; https://github.com/termux-pacman/glibc-packages |
| `box64-0.4.4.tzst` | Box64 `0.4.4` | MIT（见 `LICENSES/MIT.txt`） | https://github.com/ptitSeb/box64 |
| `container_pattern.tzst` | Winlator v11.3.0 Wine prefix 模板 | LGPL-2.1-or-later（Winlator） | https://github.com/BR-get/winlator-app |
| `common_dlls.json` | Winlator v11.3.0 DLL 复制列表 | LGPL-2.1-or-later（Winlator） | https://github.com/BR-get/winlator-app |
| `default.box64rc` | Box64 / Winlator 默认配置 | MIT（Box64） | https://github.com/BR-get/winlator |
| `env_vars.json` | Winlator Box64 环境元数据 | LGPL-2.1-or-later（Winlator） | https://github.com/BR-get/winlator |

对应的 LGPL-2.1-or-later 许可证全文位于 `LICENSES/LGPL-2.1-or-later.txt`；Winlator fork 的修改声明与源代码位于 `BR-get/winlator`、`BR-get/winlator-app` 的 `schlen/main` 分支喵。rootfs 内未打包独立 LICENSE 文件，后续需按 `/lib/apk/db/installed` 或上游 Wine/glibc 包逐项补齐版权清单喵。

## 5. Alpine guest 逐包许可清单

- 2026-12-16 使用快照模式启动 Alpine guest，导出了 `/lib/apk/db/installed`：共 **85 个包**、**27 种许可表达式**喵。
- 逐包名称、版本与许可表达式见 [`ALPINE_GUEST_PACKAGES.md`](ALPINE_GUEST_PACKAGES.md)喵。

## 6. 待补充项

- 按 `ALPINE_GUEST_PACKAGES.md` 为 Alpine guest 各包补充源码获取说明与尚缺的许可证全文：Alpine 源码可按 `https://git.alpinelinux.org/aports/tree/main/<package>` 或 `community/<package>` 获取，当前已附常见许可证文本与 Alpine 官方包页面链接喵。
- 验证 FreeHand 0.1.5 包内容与 `v0.1.5` tag 源码的对应构建哈希（commit 已固定，源 tarball SHA256 仍可进一步核对）喵。
