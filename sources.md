# Upstream extension sources

Manga Hub currently mirrors one verified, Mihon-compatible upstream repository.

## Keiyoushi

- Project: https://github.com/keiyoushi/extensions
- Upstream index: https://github.com/keiyoushi/extensions/raw/repo/index.pb
- Source code: https://github.com/keiyoushi/extensions-source
- Purpose: community-maintained extension repository for Mihon and compatible forks.

Manga Hub's scheduled workflow synchronizes the published `repo` branch from Keiyoushi. APK download links and the upstream signing-key fingerprint are preserved.

## Additional sources

No second upstream has been added yet. A separate repository should only be included after verifying Mihon compatibility, maintenance status, provenance, index format, and signing-key behavior.

A genuine combined index needs to merge valid extension metadata, not concatenate `index.pb` files. Until that work is implemented and tested, Manga Hub remains a mirror of Keiyoushi rather than claiming to aggregate multiple upstreams.
