# Manga Hub

A personal Mihon-compatible extension repository endpoint, maintained by **JYXTI**.

Manga Hub currently mirrors the published extension index from [Keiyoushi](https://github.com/keiyoushi/extensions). It keeps the upstream APK signing-key fingerprint and download links intact; it does not re-sign, modify, or claim ownership of third-party extensions.

## First sync

The first automated run needs to be started manually:

1. Open [Manga Hub Actions](https://github.com/JYXTI/Manga-Hub/actions/workflows/sync-keiyoushi.yml).
2. Select **Sync Keiyoushi extension repository**.
3. Click **Run workflow**, keep the `main` branch selected, and confirm **Run workflow**.
4. Open the run and wait for the `sync` job to finish successfully.

The workflow initializes Git with SHA-256 object format to match this repository's GitHub setting.

## Add Manga Hub to Mihon

Only after the first sync succeeds, add this repository URL in Mihon:

```
https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb
```

In Mihon, open **Browse → Extensions → Extension repos → Add** (labels can vary by app version), paste the URL, and save it. Refresh the Extensions screen afterwards.

**Important:** only trust the repository after checking that the URL is exactly the one above. Third-party extensions have broad access to the reader app and may be unsafe. Read [Mihon's extension safety guidance](https://mihon.app/docs/faq/browse/extensions).

## Automatic updates

The GitHub Actions workflow in `.github/workflows/sync-keiyoushi.yml`:
- runs every six hours;
- can also be started manually from the **Actions** tab;
- syncs the published `repo` branch from Keiyoushi into Manga Hub's `repo` branch;
- keeps the upstream signing-key fingerprint and extension download URLs unchanged.

The first workflow run creates the `repo` branch and publishes `index.pb`. Do not add the Mihon URL until that run succeeds.

## Current source

See [sources.md](sources.md) for upstream details.

## Roadmap

- [x] Create the Manga Hub project and documentation.
- [x] Add an automated Keiyoushi mirror workflow.
- [ ] Verify the first sync and Mihon installation.
- [ ] Evaluate additional Mihon-compatible upstreams before attempting a true multi-source merged index.

A merged index cannot safely be made by simply concatenating repository files. It must preserve valid extension metadata, download URLs, and signer information.

## Disclaimer

Manga Hub is an independent community project. It is not affiliated with or endorsed by Mihon, Tachiyomi, or Keiyoushi. Extension availability, compatibility, code, and content access are controlled by the respective upstream maintainers.
