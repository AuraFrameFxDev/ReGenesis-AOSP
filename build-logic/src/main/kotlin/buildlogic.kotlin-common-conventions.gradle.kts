/*
 * Common Kotlin conventions for AeGenesis project
 * This configuration applies to all Kotlin modules in the project
 */

// Kotlin plugin should be applied at project level, not in common conventions
// Android modules get Kotlin support from Android plugin
// Pure JVM modules should apply Kotlin plugin directly in their build.gradle.kts

// Repository declarations are handled in settings.gradle.kts

dependencies {
    constraints {
        add("implementation", "org.apache.commons:commons-text:1.13.0")
    }
    add("testImplementation", "org.jetbrains.kotlin:kotlin-test:2.0.0")
    add("testImplementation", "org.junit.jupiter:junit-jupiter:5.12.1")
}

// Java and Kotlin toolchain configuration should be handled at project level
// Android modules get toolchain configuration from Android plugin
// Pure JVM modules should configure toolchain in their own build.gradle.kts
