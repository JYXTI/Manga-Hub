# Extension source channels

Manga Hub maintains two separate Mihon repository channels. They are intentionally separate because each index declares the signing key trusted for its extension packages.

## 1. Keiyoushi mirror

- Upstream project: https://github.com/keiyoushi/extensions
- Upstream index: https://github.com/keiyoushi/extensions/raw/repo/index.pb
- Source code: https://github.com/keiyoushi/extensions-source
- Manga Hub index: https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb

Manga Hub's scheduled workflow mirrors the published Keiyoushi `repo` branch. APK download links and the upstream signing-key fingerprint are preserved.

## 2. Manga Hub Custom

- Project: https://github.com/JYXTI/Manga-Hub
- Source modules: `custom-sources/<language>/<slug>`
- Manga Hub index: https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb
- Status: the index branch is created after the first signed custom extension is built and published.

This channel is for website-specific extensions developed in this project. Each website requires its own compatible Kotlin source module. The build workflow does not inspect or process GitHub issue requests.

## Adding future upstream repositories

A further upstream repository should be added only after verifying Mihon compatibility, maintenance status, provenance, index format, and signing-key behavior. Repository index files cannot safely be merged by concatenating protobuf files. A true merge must preserve every extension's metadata, download links, and signer trust.
