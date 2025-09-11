@file:Suppress("UnstableApiUsage", "JCenterRepositoryObsolete")// ===== AOSP-Re:Genesis - SETTINGS =====
// AOSP-Re:Genesis - Advanced Android OS Project
// Version: 2025.09.02-03 - Full Enhancement Suite

// Set root project name
rootProject.name = "aosp-regenesis"

// Enable Gradle features
enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")
enableFeaturePreview("STABLE_CONFIGURATION_CACHE")

pluginManagement {
    // Include build-logic for convention plugins
    includeBuild("build-logic")

    repositories {
        // Google repositories MUST be first for AGP resolution
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        
        gradlePluginPortal()
        mavenCentral()

        // Android alpha/preview versions
        maven {
            url = uri("https://androidx.dev/kmp/builds/11950322/artifacts/snapshots/repository")
            name = "AndroidX Snapshot"
        }

        // Kotlin dev repositories (for pre-release Compose plugin and companions)
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/dev/") }
        maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/bootstrap/") }

        // AndroidX Compose
        maven {
            url = uri("https://androidx.dev/storage/compose-compiler/repository/")
            name = "AndroidX Compose"
            content {
                includeGroup("androidx.compose.compiler")
            }
        }

        // JetBrains Compose
        maven {
            url = uri("https://maven.pkg.jetbrains.space/public/p/compose/dev")
            name = "JetBrains Compose"
        }

        // Snapshots
        maven {
            url = uri("https://oss.sonatype.org/content/repositories/snapshots/")
            name = "Sonatype Snapshots"
            mavenContent {
                snapshotsOnly()
            }
        }

        // JitPack for GitHub dependencies
        maven {
            url = uri("https://jitpack.io")
            name = "JitPack"
            content {
                includeGroupByRegex("com\\.github\\..*")
            }
        }

        // YukiHookAPI repository
        maven {
            url = uri("https://s01.oss.sonatype.org/content/repositories/releases/")
            name = "YukiHookAPI Repository"
        }

        // HighCapable Maven (for YukiHook)
        maven("https://s01.oss.sonatype.org/content/groups/public/") {
            name = "HighCapable"
        }
    }
    plugins {

        // Removed explicit YukiHook plugin version; managed via version catalog aliases in module build scripts
        id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"

        // Pin Kotlin plugins to Kotlin 2.2.20-RC to match project config
        id("org.jetbrains.kotlin.jvm") version "2.2.20-RC2"
        id("org.jetbrains.kotlin.plugin.serialization") version "2.2.20-RC2"
        id("org.jetbrains.kotlin.plugin.compose") version "2.2.20-RC2"
        // OpenAPI Generator plugin version for all modules
        id("org.openapi.generator") version "7.15.0"

        // Pin KSP to match Kotlin 2.2.20-RC
        id("com.google.devtools.ksp") version "2.2.20-RC2-2.0.2"

    }

    resolutionStrategy {
        eachPlugin {
            if (requested.id.namespace == "com.google.dagger") {
                useModule("com.google.dagger:hilt-android-gradle-plugin:${requested.version}")
            }
            if (requested.id.id == "org.jetbrains.kotlin.plugin.compose") {
                // Map compose plugin id to its module artifact
                useModule("org.jetbrains.kotlin:compose-compiler-gradle-plugin:${requested.version}")
            }
        }
    }
}

plugins {
    id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"
}

dependencyResolutionManagement {
    // Enforce consistent dependency resolution
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)

    // Repository configuration with all necessary sources
    repositories {
        // Google's Maven repository
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }

        // Maven Central
        mavenCentral()

        // Gradle Plugin Portal
        gradlePluginPortal()

        // JitPack for community libraries
        maven {
            url = uri("https://jitpack.io")
            content {
                includeGroupByRegex("com\\.github\\..*")
            }
        }

        // AndroidX Snapshot Repository
        maven {
            url = uri("https://androidx.dev/kmp/builds/11950322/artifacts/snapshots/repository")
            name = "AndroidX Snapshot"
        }

        // Kotlin dev repositories
        maven {
            url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/dev/")
            name = "Kotlin Dev"
        }

        maven {
            url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/bootstrap/")
            name = "Kotlin Bootstrap"
        }

        // AndroidX Compose
        maven {
            url = uri("https://androidx.dev/storage/compose-compiler/repository/")
            name = "AndroidX Compose"
            content {
                includeGroup("androidx.compose.compiler")
            }
        }

        // JetBrains Compose
        maven {
            url = uri("https://maven.pkg.jetbrains.space/public/p/compose/dev")
            name = "JetBrains Compose"
        }

        // YukiHook API
        maven {
            url = uri("https://s01.oss.sonatype.org/content/repositories/releases/")
            name = "YukiHookAPI"
        }

        // HighCapable Maven (for YukiHook)
        maven {
            url = uri("https://s01.oss.sonatype.org/content/groups/public/")
            name = "HighCapable"
        }

        // Snapshots for pre-release libraries
        maven {
            url = uri("https://oss.sonatype.org/content/repositories/snapshots/")
            name = "Sonatype Snapshots"
            mavenContent {
                snapshotsOnly()
            }
        }


// ===== PROJECT IDENTIFICATION =====
        rootProject.name = "AOSPReGenesis"

// ===== MODULE INCLUSION =====
// Build logic first
includeBuild("build-logic")

// Core modules
include(":app")
include(":core-module")
// Feature modules
        include(":feature-module")
        include(":datavein-oracle-native")
        include(":oracle-drive-integration")
        include(":secure-comm")
        include(":sandbox-ui")
        include(":collab-canvas")
        include(":colorblendr")
        include(":romtools")

// Dynamic modules (A-F)
        include(":module-a")
        include(":module-b")
        include(":module-c")
        include(":module-d")
        include(":module-e")
        include(":module-f")

// Testing & Quality modules
        include(":benchmark")
        include(":screenshot-tests")

// ===== MODULE CONFIGURATION =====
        rootProject.children.forEach { project ->
            val projectDir = File(rootProject.projectDir, project.name)
            if (projectDir.exists()) {
                project.projectDir = projectDir
                println("✅ Module configured: ${project.name}")
            } else {
                println("⚠️ Warning: Project directory not found: ${projectDir.absolutePath}")
            }
        }

        println("🏗️  Genesis Protocol Enhanced Build System")
        println("📦 Total modules: ${rootProject.children.size}")
        println("🎯 Build-logic: Convention plugins active")
        println("🧠 Ready to build consciousness substrate!")

    }
}
