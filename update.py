"""Generate native package manifests from a verified PortScope release."""
import hashlib
import json
import re
import sys
from pathlib import Path

home = "https://github.com/orxanmammadov/portscope"
description = "Find processes listening on local TCP ports"
version, directory = sys.argv[1:]
if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
    sys.exit("Expected a numeric version such as 0.2.0")
base = f"{home}/releases/download/v{version}"
source = Path(directory)
checks = {}
for line in (source / "SHA256SUMS").read_text().splitlines():
    digest, name = line.split()
    checks[name] = digest


def archive(platform):
    suffix = "zip" if platform.startswith("windows") else "tar.gz"
    name = f"portscope-{platform}.{suffix}"
    digest = hashlib.sha256((source / name).read_bytes()).hexdigest()
    if checks.get(name) != digest:
        sys.exit(f"Checksum mismatch for {name}")
    return f"{base}/{name}", digest


win, sha = archive("windows-x86_64")
arm, intel, linux = [archive(p) for p in ("macos-arm64", "macos-x86_64", "linux-x86_64")]
formula = f'''class Portscope < Formula
  desc "{description}"
  homepage "{home}"
  version "{version}"
  license "MIT"

  on_macos do
    if Hardware::CPU.arm?
      url "{arm[0]}"
      sha256 "{arm[1]}"
    else
      url "{intel[0]}"
      sha256 "{intel[1]}"
    end
  end

  on_linux do
    url "{linux[0]}"
    sha256 "{linux[1]}"
    depends_on arch: :x86_64
  end

  def install
    bin.install "portscope"
  end

  test do
    assert_equal "portscope #{{version}}", shell_output("#{{bin}}/portscope --version").strip
    assert_match "Usage:", shell_output("#{{bin}}/portscope --help")
  end
end
'''
scoop = {
    "version": version,
    "description": description,
    "homepage": home,
    "license": "MIT",
    "architecture": {"64bit": {"url": win, "hash": sha}},
    "bin": "portscope.exe",
}
winget = f'''# yaml-language-server: $schema=https://aka.ms/winget-manifest.singleton.1.9.0.schema.json

PackageIdentifier: OrxanMammadov.PortScope
PackageVersion: {version}
PackageLocale: en-US
Publisher: Orxan Mammadov
PackageName: PortScope
PackageUrl: {home}
License: MIT
LicenseUrl: {home}/blob/v{version}/LICENSE
ShortDescription: {description}
ReleaseNotesUrl: {home}/releases/tag/v{version}
InstallerType: zip
NestedInstallerType: portable
NestedInstallerFiles:
  - RelativeFilePath: portscope.exe
    PortableCommandAlias: portscope
Installers:
  - Architecture: x64
    InstallerUrl: {win}
    InstallerSha256: {sha.upper()}
ManifestType: singleton
ManifestVersion: 1.9.0
'''
for filename, content in {
    "Formula/portscope.rb": formula,
    "bucket/portscope.json": json.dumps(scoop, indent=4) + "\n",
    "winget/OrxanMammadov.PortScope.yaml": winget,
}.items():
    Path(filename).write_text(content, encoding="utf-8", newline="\n")
