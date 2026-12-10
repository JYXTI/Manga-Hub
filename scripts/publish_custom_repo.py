#!/usr/bin/env python3
"""Build a Mihon v2 repository index from Keiyoushi extension build metadata."""

from __future__ import annotations

import gzip
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

from google.protobuf import json_format
import index_pb2


def content_warning_value(value: object) -> int:
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        normalized = value.upper().removeprefix("CONTENT_WARNING_")
        values = {"UNSPECIFIED": 0, "SAFE": 1, "MIXED": 2, "NSFW": 3}
        if normalized in values:
            return values[normalized]
    raise ValueError(f"Unsupported contentWarning value: {value!r}")


def main() -> None:
    if len(sys.argv) != 5:
        raise SystemExit(
            "Usage: publish_custom_repo.py ARTIFACTS_DIR OUTPUT_DIR RELEASE_TAG SIGNING_FINGERPRINT"
        )

    artifacts_dir = Path(sys.argv[1]).resolve()
    output_dir = Path(sys.argv[2]).resolve()
    release_tag = sys.argv[3]
    fingerprint = sys.argv[4].lower().replace(":", "")
    repository = "JYXTI/Manga-Hub"

    if not re.fullmatch(r"[0-9a-f]{64}", fingerprint):
        raise SystemExit("Signing fingerprint must be a 64-character SHA-256 hex string.")

    info_files = sorted(artifacts_dir.glob("**/keiyoushi-source-info.json"))
    if not info_files:
        raise SystemExit("No keiyoushi-source-info.json files found; no extensions were built.")

    extensions = []
    html_links: list[tuple[str, str]] = []
    seen_packages: set[str] = set()

    for info_file in info_files:
        info = json.loads(info_file.read_text(encoding="utf-8"))
        package_name = str(info["packageName"])
        if package_name in seen_packages:
            raise SystemExit(f"Duplicate extension package name: {package_name}")
        seen_packages.add(package_name)

        apk_dir = info_file.parent / "outputs" / "apk" / "release"
        jar_dir = info_file.parent / "outputs" / "jar" / "release"
        apks = sorted(apk_dir.glob("*.apk"))
        jars = sorted(jar_dir.glob("*.jar"))
        if len(apks) != 1:
            raise SystemExit(f"{package_name}: expected one release APK in {apk_dir}, found {len(apks)}")
        if len(jars) != 1:
            raise SystemExit(f"{package_name}: expected one release JAR in {jar_dir}, found {len(jars)}")

        apk_name = apks[0].name
        jar_name = jars[0].name
        release_base = (
            f"https://github.com/{repository}/releases/download/"
            f"{quote(release_tag, safe='')}"
        )

        sources = []
        for source in info["sources"]:
            sources.append(
                index_pb2.Source(
                    id=int(source["id"]),
                    name=str(source["name"]),
                    language=str(source["lang"]),
                    homeUrl=str(source["baseUrl"]),
                    mirrorUrls=list(source.get("mirrorUrls") or []),
                )
            )

        extension = index_pb2.Extension(
            name=str(info["name"]),
            packageName=package_name,
            resources=index_pb2.Resources(
                apkUrl=f"{release_base}/{quote(apk_name)}",
                jarUrl=f"{release_base}/{quote(jar_name)}",
            ),
            extensionLib=str(info["extensionLib"]),
            versionCode=int(info["versionCode"]),
            versionName=str(info["versionName"]),
            contentWarning=content_warning_value(info["contentWarning"]),
            sources=sources,
        )
        extensions.append(extension)
        html_links.append((f"{release_base}/{quote(apk_name)}", f"Mihon: {info['name']}"))

    extensions.sort(key=lambda item: item.packageName)
    index = index_pb2.Index(
        name="Manga Hub Custom",
        badgeLabel="HUB",
        signingKey=fingerprint,
        contact=index_pb2.Contact(website=f"https://github.com/{repository}"),
        extensionList=index_pb2.ExtensionList(extensions=extensions),
    )

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "index.json").write_text(
        json_format.MessageToJson(
            index,
            preserving_proto_field_name=True,
        )
        + "\n",
        encoding="utf-8",
    )
    (output_dir / "index.pb").write_bytes(
        gzip.compress(index.SerializeToString(deterministic=True), mtime=0)
    )
    (output_dir / "repo.json").write_text(
        json.dumps(
            {
                "index_v2": f"https://github.com/{repository}/raw/custom-repo/index.pb",
                "meta": {
                    "name": "Manga Hub Custom",
                    "website": f"https://github.com/{repository}",
                    "signingKeyFingerprint": fingerprint,
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    page = [
        "<!doctype html>",
        '<html lang="en">',
        "<head><meta charset=\"utf-8\"><title>Manga Hub Custom Extensions</title></head>",
        "<body><h1>Manga Hub Custom Extensions</h1><ul>",
    ]
    for url, label in html_links:
        page.append(f'<li><a href="{html.escape(url, quote=True)}">{html.escape(label)}</a></li>')
    page.extend(["</ul></body>", "</html>"])
    (output_dir / "index.html").write_text("\n".join(page) + "\n", encoding="utf-8")

    print(f"Generated Manga Hub Custom index with {len(extensions)} extension(s).")


if __name__ == "__main__":
    main()
