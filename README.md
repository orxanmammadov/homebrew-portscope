# PortScope packages

Install [PortScope](https://github.com/orxanmammadov/portscope) from its upstream release archives. Choose one method, then check `portscope --version` and `portscope 3000`.

## Homebrew

```sh
brew install orxanmammadov/portscope/portscope
```

Supports Apple silicon, Intel Macs and x86-64 Linux with a compatible glibc. To upgrade, run `brew update && brew upgrade orxanmammadov/portscope/portscope`.

## Scoop

For Windows x64 with Scoop installed, run in PowerShell:

```powershell
scoop bucket add orxan-portscope https://github.com/orxanmammadov/homebrew-portscope
scoop install orxan-portscope/portscope
```

Run `scoop update portscope` to upgrade.

## WinGet

This repository supplies a local WinGet manifest. Use Scoop if local manifests are disabled on your computer. From PowerShell on Windows x64:

```powershell
git clone https://github.com/orxanmammadov/homebrew-portscope.git
cd homebrew-portscope
winget validate --manifest .\winget
winget install --manifest .\winget
```

## Updating the manifests

Download all four archives and SHA256SUMS for one upstream release into an empty directory. Run `python update.py 0.2.0 path/to/downloads` with the corresponding version. The script verifies the archives against SHA256SUMS before writing the manifests. Review the changes and verify the package installs before tagging.
