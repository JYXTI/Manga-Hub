# New source template

Copy this directory to `custom-sources/<language>/<source-slug>/`.

Then:
1. Rename the Kotlin package and class to match the source slug.
2. Set the real source name, language, HTTPS base URL, and content warning in `build.gradle.kts`.
3. Implement every TODO in the Kotlin source using the current Keiyoushi `KeiSource` API.
4. Add tests and verify search, manga details, chapter lists, and page images.
5. Open a pull request or commit your finished module to the `main` branch.

This template deliberately contains unimplemented methods. It is scaffolding, not an installable extension.
