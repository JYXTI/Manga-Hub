# Extension source channels

Manga Hub maintains two separate Mihon repository channels. They are intentionally separate because each index declares the signing key trusted for its extension packages.

## 1. Keiyoushi mirror

- Upstream project: https://github.com/keiyoushi/extensions
- Upstream index: https://github.com/keiyoushi/extensions/raw/repo/index.pb
- Source code: https://github.com/keiyoushi/extensions-source
- Manga Hub index: https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb

Manga Hub's scheduled workflow mirrors the published Keiyoushi `repo` branch. APK download links and the upstream signing-key fingerprint are preserved.

### Already included: BaeToon

BaeToon is already an existing English Mihon extension in Keiyoushi's source repository. Its module is `src/en/baetoon`, its configured website is `https://baetoon.com`, and the current Manga Hub mirror's published listing contains `tachiyomi-en.baetoon-v1.6.0.apk`.

You do not need a custom Manga Hub extension for BaeToon. Install **Baetoon** from Mihon's Extensions screen after refreshing the Keiyoushi or Manga Hub repository. Upstream implementation and updates remain maintained by Keiyoushi.

## 2. Manga Hub Custom

- Project: https://github.com/JYXTI/Manga-Hub
- Source modules: `custom-sources/<language>/<slug>`
- Manga Hub index: https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb
- Status: the index branch is created after the first signed custom extension is built and published.

This channel is for website-specific extensions developed in this project. Each website requires its own compatible Kotlin source module. The build workflow does not inspect or process GitHub issue requests.

## Current requests checked

- **FreeManhwa** (`freemanhwa.net`): no matching source module was found in the current Keiyoushi extension source tree. A custom adapter may be needed. The homepage and series catalogue are discoverable, but the supplied example chapter page could not be fetched for technical inspection, so chapter-image extraction still needs verification.
- **Rive Manga** (`rivestream.app`): the request needs correction before development. Its "Website URL" field points to a FreeManhwa chapter URL, while its sample series and chapter fields both point to the same Rive `/read?type=manga&id=...` URL. The Rive page could not be inspected, so the actual catalogue and distinct chapter URL are not yet verified.

These notes are based on public source-tree/index checks and the request fields. They do not mean those websites have been implemented as extensions.

## Adding future upstream repositories

A further upstream repository should be added only after verifying Mihon compatibility, maintenance status, provenance, index format, and signing-key behavior. Repository index files cannot safely be merged by concatenating protobuf files. A true merge must preserve every extension's metadata, download links, and signer trust.
