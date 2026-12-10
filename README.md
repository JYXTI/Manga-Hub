# Manga Hub

A personal Mihon-compatible extension project, maintained by **JYXTI**.

Manga Hub currently mirrors the published extension index from [Keiyoushi](https://github.com/keiyoushi/extensions). It preserves the upstream APK signing-key fingerprint and download links. Custom website sources are a separate development task: each website needs a compatible extension before Mihon can browse it.

## Add Manga Hub to Mihon

After the sync workflow has completed successfully, add this repository URL in Mihon:

```
https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb
```

In Mihon, open **Browse → Extensions → Extension repos → Add** (labels vary by app version), paste the URL, and save it. Refresh the Extensions screen afterwards.

## Request your own website

Use the [Request a manga website form](https://github.com/JYXTI/Manga-Hub/issues/new?template=request-source.yml) to submit a website you want supported.

Please include the website homepage and, when possible, one public manga page and one chapter page. We will need to inspect the site's structure and develop a compatible Mihon extension. A URL by itself cannot be added as a working Mihon source, and not every website will be technically compatible.

Requests do not guarantee that an extension can be built. Manga Hub will not build extensions intended to bypass logins, paywalls, DRM, or other access controls.

## Automatic Keiyoushi sync

The workflow in `.github/workflows/sync-keiyoushi.yml`:
- runs every six hours;
- can be started manually from the **Actions** tab;
- mirrors the published Keiyoushi `repo` branch into Manga Hub's `repo` branch;
- preserves Keiyoushi's signing-key fingerprint and extension download URLs.

The current `repo` branch is a Keiyoushi mirror. It does not yet contain custom website extensions. Custom extensions need their own build and publishing pipeline before being included safely alongside the mirrored catalogue.

## Current source

See [sources.md](sources.md) for the upstream repository details.

## Roadmap

- [x] Create the Manga Hub project and documentation.
- [x] Set up an automated Keiyoushi mirror.
- [x] Add a form for requesting custom websites.
- [ ] Develop and test the first custom website extension.
- [ ] Publish custom extensions with a stable signing key.
- [ ] Integrate custom extensions with the mirrored repository index.

A combined catalogue must preserve valid extension metadata, APK download URLs, and signing information. Repository index files cannot simply be concatenated.

## Disclaimer

Manga Hub is an independent community project. It is not affiliated with or endorsed by Mihon, Tachiyomi, or Keiyoushi. Extensions connect to third-party websites; availability, compatibility, code, and content are controlled by their respective maintainers.
