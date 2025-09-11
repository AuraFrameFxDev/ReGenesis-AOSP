// ==== GENESIS PROTOCOL - BUILD LOGIC SETTINGS ====

pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
        // Add Kotlin dev repository for KSP
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/dev/") }
        // Add Maven repository for KSP releases
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/bootstrap/") }
    }
    
    resolutionStrategy {
        eachPlugin {
            when (requested.id.namespace) {
                "com.google.devtools.ksp" -> useModule("com.google.devtools.ksp:com.google.devtools.ksp.gradle.plugin:${requested.version}")
                "com.google.dagger.hilt.android" -> useModule("com.google.dagger:hilt-android-gradle-plugin:${requested.version}")
            }
        }
    }
}

enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")

dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
        // Add Kotlin dev repository for KSP
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/dev/") }
        // Add Maven repository for KSP releases
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/bootstrap/") }
    }
}

// Add toolchain repositories to satisfy Gradle's Java toolchain provisioning requirements
plugins {
    id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"
}

rootProject.name = "build-logic"
