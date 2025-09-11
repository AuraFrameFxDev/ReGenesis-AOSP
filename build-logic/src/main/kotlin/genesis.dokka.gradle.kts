import java.net.URI

// Dokka convention plugin for AOSP-ReGenesis
// Centralizes all Dokka configuration for consistent documentation across modules

plugins {
    id("org.jetbrains.dokka")
}

tasks.withType<org.jetbrains.dokka.gradle.DokkaTask>().configureEach {
    dokkaSourceSets {
        configureEach {
            // Skip test sources by default
            if (name.contains("test", ignoreCase = true)) {
                suppress.set(true)
            }

            // External documentation links (example: Android SDK)
            externalDocumentationLink {
                url.set(URI("https://developer.android.com/reference/kotlin/").toURL())
            }
        }
    }
}
