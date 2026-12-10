# Manga Hub

A personal Mihon-compatible extension project, maintained by **JYXTI**.

Manga Hub has two separate repository channels:

- **Keiyoushi mirror**: a regularly synchronized copy of the published Keiyoushi extension index.
- **Manga Hub Custom**: a separate index for extensions built specifically for websites selected for this project.

Each website needs a compatible extension before Mihon can browse it. A website URL alone is not an installable source.

## Add the repositories to Mihon

### Keiyoushi mirror

```
https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb
```

### Manga Hub Custom

This URL becomes available only after the first custom extension is built and published:

```
https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb
```

In Mihon, open **Browse → Extensions → Extension repos → Add**, paste a repository URL, and save it. Add both separately if you want both catalogues. Refresh the Extensions screen afterwards.

## Request websites

Use the [Request a manga website form](https://github.com/JYXTI/Manga-Hub/issues/new?template=add_website.yml). Submit one website per request; you can submit as many separate requests as you need. The form includes a content classification field so general, mixed, and adult catalogues can be labelled accurately.

GitHub issues in this public repository are visible to the public. Do not include passwords, private account information, session cookies, or other secrets. Submitting a request does not automatically create an extension or guarantee that a site can be supported.

## Custom extension development

See [docs/CUSTOM-EXTENSIONS.md](docs/CUSTOM-EXTENSIONS.md) for the Kotlin starter template, one-time signing setup, build workflow, release process, and custom repository index.

The build workflow does not read GitHub issue requests. A website must be deliberately selected and implemented as a source module under `custom-sources/<language>/<slug>` before it can be built.

## Automatic Keiyoushi sync

The workflow in `.github/workflows/sync-keiyoushi.yml`:
- runs every six hours;
- can be started manually from the **Actions** tab;
- mirrors the published Keiyoushi `repo` branch into Manga Hub's `repo` branch;
- preserves Keiyoushi's signing-key fingerprint and extension download URLs.

Custom extensions use their own signing key and the separate `custom-repo` branch. The two index files must remain separate because each index declares the signing key trusted for its extension packages.

## Disclaimer

Manga Hub is an independent project. It is not affiliated with or endorsed by Mihon, Tachiyomi, or Keiyoushi. Extensions connect to third-party websites; availability, compatibility, code, and content are controlled by their respective maintainers.
