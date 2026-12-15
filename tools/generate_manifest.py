#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Shundebo
# SPDX-License-Identifier: Apache-2.0
"""Generate MANIFEST.json for a Schlen Terminal asset release.

The source tree layout mirrors the old `prebuilt/` directory:

  <root>/qemu/guest/*
  <root>/qemu/guest-extras/*
  <root>/agent-packages/*
  <root>/alpine-extra/openssh/*.apk

Artifact URLs point at GitHub Release assets by default.  Run this script from
the schlen-assets repository after preparing the release upload directory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SAFE_FILE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")

RELEASE_BASE = "https://github.com/BR-get/schlen-assets/releases/download/{tag}/"
NOTICE_FILE = "THIRD_PARTY_NOTICES.md"

ALPINE_APORTS = "https://gitlab.alpinelinux.org/alpine/aports/-/tree/master/main"
ALPINE_RELEASES = "https://dl-cdn.alpinelinux.org/alpine/v3.25/releases/aarch64/"
ALPINE_PACKAGE_BASE = "https://pkgs.alpinelinux.org/package/v3.25/main/aarch64/"

OPENSSH_PACKAGES: dict[str, str] = {
    "bash-5.3.9-r2.apk": "GPL-3.0-or-later",
    "bash-binsh-5.3.9-r2.apk": "GPL-3.0-or-later",
    "busybox-1.38.0-r9.apk": "GPL-2.0-only",
    "libcrypto3-3.5.10-r0.apk": "Apache-2.0",
    "libedit-20260512.3.1-r0.apk": "BSD-3-Clause",
    "libncursesw-6.6_p20261114-r0.apk": "X11",
    "musl-1.2.6-r7.apk": "MIT",
    "ncurses-terminfo-base-6.6_p20261114-r0.apk": "X11",
    "openssh-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-client-common-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-client-default-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-keygen-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-server-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-server-common-10.6_p2-r0.apk": "SSH-OpenSSH",
    "openssh-sftp-server-10.6_p2-r0.apk": "SSH-OpenSSH",
    "readline-8.3.3-r1.apk": "GPL-3.0-or-later",
    "zlib-1.4-r0.apk": "Zlib",
}


def package_name(apk_name: str) -> str:
    """Strip the Alpine version/release suffix from an apk filename."""
    return apk_name.removesuffix(".apk").rsplit("-", 2)[0]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def artifact(
    root: Path,
    base_url: str,
    group_id: str,
    file_name: str,
    license_name: str,
    source_url: str,
    install_path: str,
    description: str,
    *,
    artifact_id: str | None = None,
    dependencies: list[str] | None = None,
) -> dict:
    if not SAFE_FILE_NAME.match(file_name):
        raise ValueError(f"unsafe file name: {file_name!r}")
    path = root / group_id / file_name
    if not path.is_file():
        raise FileNotFoundError(f"missing asset: {path}")
    return {
        "id": artifact_id or file_name,
        "fileName": file_name,
        "url": base_url + file_name,
        "sha256": sha256_file(path),
        "sizeBytes": path.stat().st_size,
        "license": license_name,
        "licenseFile": NOTICE_FILE,
        "sourceUrl": source_url,
        "installPath": install_path,
        "description": description,
        "dependencies": dependencies or [],
    }


def build_manifest(root: Path, release_tag: str, asset_set_version: str, created_at: str) -> dict:
    base_url = RELEASE_BASE.format(tag=release_tag)
    # The first 29 runtime artifacts stay hosted in the published assets-v1 release;
    # newer groups (such as Winlator) are uploaded to the current release tag.
    legacy_base_url = RELEASE_BASE.format(tag="assets-v1")
    legacy_base_url_used = legacy_base_url
    winlator_base_url = RELEASE_BASE.format(tag="assets-v2")

    qemu_guest_files = [
        ("vmlinuz-virt", "GPL-2.0-only", f"{ALPINE_APORTS}/linux-virt", "qemu/vmlinuz-virt", "Alpine linux-virt kernel for the QEMU TCG guest"),
        ("initramfs-virt", "GPL-2.0-only", f"{ALPINE_APORTS}/linux-virt", "qemu/initramfs-virt", "Alpine initramfs with injected ext4/jbd2/mbcache/crc16 modules"),
        ("alpine-root.qcow2", "Multiple (see THIRD_PARTY_NOTICES.md)", "https://alpinelinux.org/", "qemu/alpine-root.qcow2", "Alpine 3.25 AArch64 guest root disk (4 GB virtual, compacted qcow2)"),
        ("config-virt", "GPL-2.0-only", f"{ALPINE_APORTS}/linux-virt", "qemu/config-virt", "Alpine linux-virt kernel configuration"),
    ]
    qemu_guest = [
        artifact(root, legacy_base_url_used, "qemu/guest", name, lic, src, install, desc)
        for name, lic, src, install, desc in qemu_guest_files
    ]

    qemu_extras_files = [
        ("alpine-minirootfs-3.25.0-aarch64.tar.gz", "Multiple (see THIRD_PARTY_NOTICES.md)", ALPINE_RELEASES, "qemu/guest-extras/alpine-minirootfs-3.25.0-aarch64.tar.gz", "Alpine 3.25 AArch64 minirootfs archive for PRoot/extra image setup"),
        ("modloop-virt", "GPL-2.0-only", f"{ALPINE_APORTS}/linux-virt", "qemu/guest-extras/modloop-virt", "Alpine linux-virt module loop image"),
    ]
    qemu_extras = [
        artifact(root, legacy_base_url_used, "qemu/guest-extras", name, lic, src, install, desc)
        for name, lic, src, install, desc in qemu_extras_files
    ]

    agent_files = [
        ("freehand-0.1.5-aarch64-musl-alpine.tar.zst", "MIT", "https://github.com/microsoft/FreeHand", "freehand", "FreeHand 0.1.5 shared Agent package (aarch64 musl alpine)", []),
        ("freehand-0.1.5.manifest.json", "Apache-2.0", "https://github.com/BR-get/schlen-terminal", "freehand", "Schlen package manifest for FreeHand 0.1.5", ["freehand-0.1.5-aarch64-musl-alpine.tar.zst"]),
        ("opencode-2.5.1-aarch64-musl-alpine.tar.zst", "MIT", "https://github.com/anomalyco/opencode", "opencode", "OpenCode 2.5.1 shared Agent package (aarch64 musl alpine)", []),
        ("opencode-2.5.1.manifest.json", "Apache-2.0", "https://github.com/BR-get/schlen-terminal", "opencode", "Schlen package manifest for OpenCode 2.5.1", ["opencode-2.5.1-aarch64-musl-alpine.tar.zst"]),
        ("grok-build-1.0.45-aarch64-musl-alpine.tar.zst", "Apache-2.0", "https://github.com/xai-org/grok-build", "grok-build", "Grok Build 1.0.45 shared Agent package (aarch64 musl alpine)", []),
        ("grok-build-1.0.45.manifest.json", "Apache-2.0", "https://github.com/BR-get/schlen-terminal", "grok-build", "Schlen package manifest for Grok Build 1.0.45", ["grok-build-1.0.45-aarch64-musl-alpine.tar.zst"]),
    ]
    agent_packages = [
        artifact(
            root, legacy_base_url_used, "agent-packages", name, lic, src,
            f"agent-packages/{name}", desc,
            artifact_id=f"{pkg}:{name}", dependencies=deps,
        )
        for name, lic, src, pkg, desc, deps in agent_files
    ]

    openssh_dir = root / "alpine-extra" / "openssh"
    actual_openssh = sorted(p.name for p in openssh_dir.glob("*.apk"))
    if actual_openssh != sorted(OPENSSH_PACKAGES):
        raise ValueError(
            "openssh package set changed: expected "
            f"{sorted(OPENSSH_PACKAGES)}, found {actual_openssh}"
        )
    openssh_artifacts = []
    for name in sorted(OPENSSH_PACKAGES):
        pkg = package_name(name)
        openssh_artifacts.append(
            artifact(
                root, legacy_base_url_used, "alpine-extra/openssh", name,
                OPENSSH_PACKAGES[name],
                ALPINE_PACKAGE_BASE + pkg,
                f"openssh/{name}",
                f"Alpine 3.25 package {pkg} for offline PRoot OpenSSH provisioning",
                artifact_id=f"openssh:{name}",
            )
        )

    winlator_files = [
        ("rootfs.tzst", "Multiple (see THIRD_PARTY_NOTICES.md)", "https://github.com/BR-get/winlator", "winlator/rootfs.tzst", "Winlator 11.3.0 glibc AArch64 RootFS with Wine 10.10 at /opt/wine"),
        ("box64-0.4.4.tzst", "MIT", "https://github.com/ptitSeb/box64", "winlator/box64-0.4.4.tzst", "Box64 0.4.4 binary for aarch64"),
        ("container_pattern.tzst", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator-app", "winlator/container_pattern.tzst", "Base Wine prefix template"),
        ("common_dlls.json", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator-app", "winlator/common_dlls.json", "Wine DLL list copied into prefix system32/syswow64"),
        ("default.box64rc", "MIT", "https://github.com/ptitSeb/box64", "winlator/default.box64rc", "Default Box64 configuration"),
        ("env_vars.json", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator", "winlator/env_vars.json", "Box64 environment metadata used by Winlator"),
    ]
    winlator_runtime = [
        artifact(root, winlator_base_url, "winlator-runtime", name, lic, src, install, desc)
        for name, lic, src, install, desc in winlator_files
    ]

    st_files = [
        ("rootfs-st.tzst", "Multiple (see THIRD_PARTY_NOTICES.md)", "https://github.com/BR-get/winlator", "rootfs/rootfs.tzst", "Winlator 11.3.0 glibc AArch64 RootFS with ELF interpreter rewritten for top.schlen.terminal"),
        ("box64-0.4.4-st.tzst", "MIT", "https://github.com/ptitSeb/box64", "rootfs/box64-0.4.4.tzst", "Box64 0.4.4 binary with ELF interpreter rewritten for top.schlen.terminal"),
        ("container_pattern.tzst", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator-app", "rootfs/container_pattern.tzst", "Base Wine prefix template"),
        ("common_dlls.json", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator-app", "rootfs/common_dlls.json", "Wine DLL list copied into prefix system32/syswow64"),
        ("default.box64rc", "MIT", "https://github.com/ptitSeb/box64", "rootfs/default.box64rc", "Default Box64 configuration"),
        ("env_vars.json", "LGPL-2.1-or-later", "https://github.com/BR-get/winlator", "rootfs/env_vars.json", "Box64 environment metadata used by Winlator"),
    ]
    winlator_runtime_st = [
        artifact(root, base_url, "winlator-runtime-st", name, lic, src, install, desc)
        for name, lic, src, install, desc in st_files
    ]

    return {
        "schemaVersion": 1,
        "assetSetVersion": asset_set_version,
        "releaseTag": release_tag,
        "createdAt": created_at,
        "baseUrl": base_url,
        "licenseNotice": NOTICE_FILE,
        "mirrorPrefixes": [],
        "groups": [
            {
                "id": "qemu-guest",
                "engine": "qemu",
                "runtimeTargets": ["QEMU_TCG"],
                "version": asset_set_version,
                "description": "Alpine AArch64 QEMU TCG guest kernel, initramfs and 4 GB root disk",
                "artifacts": qemu_guest,
            },
            {
                "id": "qemu-guest-extras",
                "engine": "qemu",
                "runtimeTargets": ["QEMU_TCG"],
                "version": asset_set_version,
                "description": "Optional Alpine minirootfs and modloop images for guest maintenance",
                "artifacts": qemu_extras,
            },
            {
                "id": "agent-packages",
                "engine": "agent",
                "runtimeTargets": ["PROOT", "QEMU_TCG"],
                "version": asset_set_version,
                "description": "Shared aarch64 musl Alpine Agent packages (FreeHand, OpenCode, Grok Build)",
                "artifacts": agent_packages,
            },
            {
                "id": "openssh-offline",
                "engine": "proot",
                "runtimeTargets": ["PROOT"],
                "version": "alpine-3.25",
                "description": "Offline Alpine 3.25 APK closure for OpenSSH provisioning inside PRoot",
                "artifacts": openssh_artifacts,
            },
            {
                "id": "winlator-runtime",
                "engine": "winlator",
                "runtimeTargets": ["WINDOWS", "ANDROID_ARM64"],
                "version": "winlator-11.3.0-box64-0.4.4",
                "description": "Console-only Winlator Windows Runtime: glibc RootFS, Wine 10.10, Box64 0.4.4, Wine prefix template",
                "artifacts": winlator_runtime,
            },
            {
                "id": "winlator-runtime-st",
                "engine": "winlator",
                "runtimeTargets": ["WINDOWS", "ANDROID_ARM64"],
                "version": "winlator-11.3.0-st-box64-0.4.4",
                "description": "ST-embedded Winlator Console Windows Runtime assets with ELF interpreter rewritten to top.schlen.terminal data path",
                "artifacts": winlator_runtime_st,
            },
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="staging root containing qemu/, agent-packages/, alpine-extra/, winlator-runtime/")
    parser.add_argument("--out", default=Path("MANIFEST.json"), type=Path)
    parser.add_argument("--release-tag", default="assets-v3")
    parser.add_argument("--asset-set-version", default="2026.12.16-assets.3")
    parser.add_argument("--created-at", default=None)
    args = parser.parse_args()

    created_at = args.created_at or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    manifest = build_manifest(args.root, args.release_tag, args.asset_set_version, created_at)
    args.out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    artifacts = [a for g in manifest["groups"] for a in g["artifacts"]]
    total_bytes = sum(a["sizeBytes"] for a in artifacts)
    print(f"wrote {args.out}: {len(manifest['groups'])} groups, {len(artifacts)} artifacts, {total_bytes} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
