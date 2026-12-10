# Custom Mihon extensions

Each supported website gets its own extension module under this directory:

```
custom-sources/
  en/
    example-site/
      build.gradle.kts
      src/eu/kanade/tachiyomi/extension/en/examplesite/ExampleSite.kt
```

Copy `_template` into a language/source folder, then replace every placeholder. Do not put a request URL in source code until it has been deliberately selected for development.

## Requirements

- Implement the source against the current [Keiyoushi extension API](https://github.com/keiyoushi/extensions-source/blob/main/CONTRIBUTING.md).
- Only access pages and image URLs that are publicly available or that the user is authorized to access.
- Do not bypass logins, subscriptions, paywalls, DRM, bot checks, or other access controls.
- Add conservative request handling, pagination, readable errors, and tests where possible.
- Increment `versionCode` whenever user-visible extension behavior changes.
- Set the correct `ContentWarning`: `SAFE`, `MIXED`, or `NSFW`. Do not label mature sources as safe.
- Never commit signing keys, passwords, session cookies, or personal tokens.

## Publishing

The `Build custom extensions` workflow compiles every module with the current Keiyoushi build system. It publishes signed APKs and a separate Mihon-compatible index to the `custom-repo` branch. The Keiyoushi mirror remains on the separate `repo` branch.

See [the setup guide](../docs/CUSTOM-EXTENSIONS.md) before the first publish.
