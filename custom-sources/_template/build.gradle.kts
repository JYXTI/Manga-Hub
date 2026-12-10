import io.github.keiyoushi.gradle.api.ContentWarning

plugins {
    alias(kei.plugins.extension)
}

keiyoushi {
    name = "Example Source"
    versionCode = 1

    // Choose SAFE, MIXED, or NSFW accurately for the website's content.
    contentWarning = ContentWarning.SAFE

    source {
        name = "Example Source"
        lang = "en"
        baseUrl = "https://example.com"
    }
}
