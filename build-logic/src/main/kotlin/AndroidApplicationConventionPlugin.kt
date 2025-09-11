// ==== GENESIS PROTOCOL - ANDROID APPLICATION CONVENTION ====
// Main application module configuration

import com.android.build.api.dsl.ApplicationExtension
import org.gradle.api.JavaVersion
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.api.artifacts.VersionCatalogsExtension
import org.gradle.api.plugins.JavaPluginExtension
import org.gradle.api.tasks.Delete
import org.gradle.kotlin.dsl.configure

class AndroidApplicationConventionPlugin : Plugin<Project> {
    /**
     * Configure the project as an Android application module with opinionated defaults and tooling.
     *
     * Applies the Android application plugin and, when the project property `enableGoogleServices`
     * is true and the AGP major version starts with `8.` or `9.`, attempts to apply the
     * `com.google.gms.google-services` plugin (failure is logged and does not fail the build).
     *
     * Configures the Android ApplicationExtension with sensible defaults:
     * - compileSdk = 36, defaultConfig minSdk = 34 and targetSdk = 36
     * - release build type: minification, resource shrinking, and ProGuard files
     * - buildFeatures: Compose enabled, BuildConfig enabled, viewBinding/dataBinding disabled
     * - compileOptions: core library desugaring enabled and Java 24 source/target compatibility
     * - packaging: resource exclusions and JNI pick-first rules
     * - lint: non-fatal defaults and specific disabled checks
     *
     * Also sets the JavaPluginExtension to Java 24, adds the desugaring dependency
     * `com.android.tools:desugar_jdk_libs:2.1.5` to `coreLibraryDesugaring`, and registers a
     * `Delete` task named `cleanKspCache` that removes common KSP/KAPT/Kotlin generated and temp
     * directories; the `preBuild` task is configured to depend on this cleanup task.
     */
    override fun apply(target: Project) {
        with(target) {
            val versionCatalog =
                extensions.findByType(VersionCatalogsExtension::class.java)?.named("libs")
            val agpVersion = versionCatalog?.findVersion("agp")?.get()?.toString() ?: "unknown"
            val enableGoogleServices =
                (findProperty("enableGoogleServices") as? String)?.toBoolean() == true

            with(pluginManager) {
                apply("com.android.application")
                // Kotlin plugin should be applied at project level, not in convention plugin
                // Compose plugin will be applied by 'genesis.android.compose' to avoid duplicate plugin application

                // Conditionally apply google-services only if explicitly enabled AND AGP major is 8 or 9
                if (enableGoogleServices && (agpVersion.startsWith("8.") || agpVersion.startsWith("9."))) {
                    runCatching { apply("com.google.gms.google-services") }
                        .onFailure { logger.warn("[genesis.android.application] Failed to apply google-services plugin: ${it.message}") }
                } else {
                    logger.lifecycle("[genesis.android.application] google-services plugin SKIPPED (enableGoogleServices=$enableGoogleServices, agpVersion=$agpVersion)")
                }
            }

            extensions.configure<ApplicationExtension> {
                compileSdk = 36 // Using API level 36

                defaultConfig {
                    minSdk = 34
                    targetSdk = 36

                    testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"

                    vectorDrawables {
                        useSupportLibrary = true
                    }
                }

                buildTypes {
                    release {
                        isMinifyEnabled = true
                        isShrinkResources = true
                        proguardFiles(
                            getDefaultProguardFile("proguard-android-optimize.txt"),
                            "proguard-rules.pro"
                        )
                    }
                }

                buildFeatures {
                    compose = true
                    buildConfig = true
                    viewBinding = false
                    dataBinding = false
                }

                compileOptions {
                    // App module DOES get desugaring dependency
                    isCoreLibraryDesugaringEnabled = true
                    // Ensure Java 24 compatibility for app
                    sourceCompatibility = JavaVersion.VERSION_24
                    targetCompatibility = JavaVersion.VERSION_24
                }

                packaging {
                    resources {
                        excludes += setOf(
                            "/META-INF/{AL2.0,LGPL2.1}",
                            "/META-INF/AL2.0",
                            "/META-INF/LGPL2.1",
                            "/META-INF/DEPENDENCIES",
                            "/META-INF/LICENSE",
                            "/META-INF/LICENSE.txt",
                            "/META-INF/NOTICE",
                            "/META-INF/NOTICE.txt",
                            "META-INF/*.kotlin_module",
                            "**/kotlin/**",
                            "**/*.txt"
                        )
                    }
                    jniLibs {
                        useLegacyPackaging = false
                        pickFirsts += listOf("**/libc++_shared.so", "**/libjsc.so")
                    }
                }

                lint {
                    warningsAsErrors = false
                    abortOnError = false
                    disable.addAll(listOf("InvalidPackage", "OldTargetApi"))
                }
            }

            // Configure Java compatibility
            extensions.configure<JavaPluginExtension> {
                sourceCompatibility = JavaVersion.VERSION_24
                targetCompatibility = JavaVersion.VERSION_24
            }

            // Kotlin JVM toolchain will be configured at project level, not in convention plugin

            // Add desugaring dependency
            target.dependencies.add("coreLibraryDesugaring", "com.android.tools:desugar_jdk_libs:2.1.5")

            // Clean tasks for app module
            tasks.register("cleanKspCache", Delete::class.java) {
                group = "build setup"
                description = "Clean KSP caches (fixes NullPointerException)"
                delete(
                    layout.buildDirectory.dir("generated/ksp"),
                    layout.buildDirectory.dir("tmp/kapt3"),
                    layout.buildDirectory.dir("tmp/kotlin-classes"),
                    layout.buildDirectory.dir("kotlin"),
                    layout.buildDirectory.dir("generated/source/ksp")
                )
            }

            tasks.named("preBuild") {
                dependsOn("cleanKspCache")
            }
        }
    }
}
