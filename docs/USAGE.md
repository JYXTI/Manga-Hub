# Using Manga Hub

Manga Hub provides two Mihon-compatible repository channels.

## Keiyoushi mirror

Add this URL to Mihon:

```
https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb
```

This mirrors Keiyoushi's published extension index and preserves its original signing information.

## Manga Hub Custom

After the first custom extension has been built and published, add:

```
https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb
```

This index is for extensions built specifically for Manga Hub websites. It does not exist until the first successful signed custom build.

## Add a repository in Mihon

Open **Browse → Extensions → Extension repos → Add**, paste the relevant URL, and save it. The menu wording may vary by Mihon version. Refresh the Extensions screen afterwards.

## Important safety note

Only add repository URLs that you trust and verify. Mihon warns that third-party repositories and extensions have full access to the app and may contain malicious code. See [Mihon's extension safety guidance](https://mihon.app/docs/faq/browse/extensions).

For custom source development, see [CUSTOM-EXTENSIONS.md](CUSTOM-EXTENSIONS.md).
