# Using Manga Hub

Manga Hub is a Mihon-compatible mirror endpoint for the Keiyoushi extension repository.

## Add it to Mihon

After the first GitHub Actions sync completes successfully, add:

```
https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb
```

In Mihon, open **Browse → Extensions → Extension repos → Add**, paste the URL, and save it. The menu wording can vary by version.

## What the mirror does

- Copies the published Keiyoushi `repo` branch to Manga Hub's `repo` branch.
- Keeps upstream extension package signatures and signing-key fingerprint unchanged.
- Keeps APK download links pointing to upstream releases.
- Refreshes automatically every six hours; it can also be run manually from GitHub Actions.

## Safety

Only trust the exact repository URL you added. Mihon warns that third-party extensions can access app data and may contain malicious code. See [Mihon's extension safety guidance](https://mihon.app/docs/faq/browse/extensions).

## Current upstream catalogue

See [sources.md](../sources.md). This is currently a mirror of one upstream, not yet a merged index of multiple independent repositories.
