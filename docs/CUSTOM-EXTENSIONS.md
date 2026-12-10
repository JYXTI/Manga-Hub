# Custom extension development and publishing

Manga Hub now has a separate custom-source build and repository pipeline. It does not read or process GitHub issue requests automatically; a website must be deliberately selected and implemented as Kotlin source code before Mihon can use it.

## Repository branches

| Branch | Purpose | Mihon URL |
|---|---|---|
| `repo` | Automatic mirror of Keiyoushi's published extension index | `https://github.com/JYXTI/Manga-Hub/raw/repo/index.pb` |
| `custom-repo` | Manga Hub's independently signed custom extensions | `https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb` |

The `custom-repo` branch is created after the first successful custom-extension build. Do not add that URL to Mihon before it exists.

## One-time signing setup

Mihon checks extension signatures. All Manga Hub custom extensions must be signed with the same private key for future updates to work without changing signer identity. The private keystore must remain secret and must be backed up safely.

On Windows, open PowerShell in a safe folder with JDK `keytool` available and run:

```powershell
keytool -genkeypair -v -keystore manga-hub-release.jks -alias mangahub -keyalg RSA -keysize 2048 -validity 10000
```

Choose and remember the keystore and key passwords. Keep the alias as `mangahub` unless you deliberately choose another one.

Convert the keystore to one-line Base64 and copy it to the clipboard:

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("$PWD\manga-hub-release.jks")) | Set-Clipboard
```

In GitHub, open **JYXTI/Manga-Hub → Settings → Secrets and variables → Actions → New repository secret**. Add these four repository secrets:

| Secret name | Value |
|---|---|
| `SIGNING_KEY` | The Base64 text copied from PowerShell |
| `ALIAS` | `mangahub` (or the alias you chose) |
| `KEY_STORE_PASSWORD` | The keystore password |
| `KEY_PASSWORD` | The key password |

Do not paste the keystore, Base64 text, or passwords into an issue, chat, commit, README, or public file. Never regenerate the key after publishing the first extension. If the keystore is lost, the existing packages cannot be updated with the same signer.

## Add a custom source module

1. Copy `custom-sources/_template` to `custom-sources/<language>/<slug>`, for example `custom-sources/en/examplemanga`.
2. Rename the example Kotlin file, class, and package so they match the module.
3. Replace the placeholder name and `https://example.com` in `build.gradle.kts`.
4. Set `ContentWarning.SAFE`, `ContentWarning.MIXED`, or `ContentWarning.NSFW` accurately.
5. Implement the `KeiSource` functions for the site's catalogue, search, manga details, chapter list, and page images.
6. Test the source against the current [Keiyoushi contribution guide](https://github.com/keiyoushi/extensions-source/blob/main/CONTRIBUTING.md).

The example in `_template` deliberately throws `UnsupportedOperationException`. It is scaffolding and is not installable until the functions are implemented.

### Access and safety boundaries

Only implement access to pages and media the reader is authorized to access. Do not bypass authentication, subscription requirements, paywalls, DRM, rate-limit protections, or other access controls. Do not store passwords, user cookies, or tokens in source code. Respect applicable law and the website's terms.

## Build and publish

Once a real module exists and the four signing secrets are set:

- A push to `main` that changes `custom-sources/**` starts **Build custom Mihon extensions**.
- You can also start it from **Actions → Build custom Mihon extensions → Run workflow**.
- The workflow checks out the SHA-256 repository correctly, fetches only the required Keiyoushi build infrastructure, signs and builds each module, creates a GitHub release, generates a Mihon v2 index, and updates the `custom-repo` branch.
- The custom repository URL to add to Mihon is:

```
https://github.com/JYXTI/Manga-Hub/raw/custom-repo/index.pb
```

The custom repository is separate from the Keiyoushi mirror because each repository index must declare the signing key used by its extensions. Add both repository URLs in Mihon if you want both catalogues available.

## Current status

- [x] Keiyoushi mirror with six-hour synchronization.
- [x] Custom source request form.
- [x] Custom extension Kotlin/Gradle starter template.
- [x] Build workflow for custom modules.
- [x] Signed APK release and Mihon v2 index publisher.
- [ ] Create and protect the permanent signing keystore secrets.
- [ ] Implement and test actual website-specific modules.
- [ ] Run the first custom build and verify Mihon installation.

The remaining unchecked tasks require the permanent signing key and real website-specific implementation. The request issues are not read by the workflow.
