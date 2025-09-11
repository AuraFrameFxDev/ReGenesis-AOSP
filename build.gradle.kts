// === GENESIS PROTOCOL ROOT BUILD CONFIGURATION ===
import org.gradle.api.JavaVersion
import org.gradle.api.Project
import org.gradle.api.plugins.JavaPluginExtension
import org.gradle.kotlin.dsl.*
import org.jetbrains.kotlin.gradle.tasks.KotlinCompile
import com.android.build.api.dsl.ApplicationExtension
import com.android.build.api.dsl.LibraryExtension

// Top-level build file where you can add configuration options common to all sub-projects/modules.
plugins {
    // Core Android plugins
    id("com.android.application") version "9.0.0-alpha02" apply false
    id("com.android.library") version "9.0.0-alpha02" apply false

    // Kotlin plugins
    kotlin("android") version "2.2.20-RC2" apply false
    kotlin("plugin.serialization") version "2.2.20-RC2" apply false

    // Hilt for dependency injection
    id("com.google.dagger.hilt.android") version "2.57.1" apply false

    // KSP for code generation
    id("com.google.devtools.ksp") version "2.2.20-RC2-2.0.2" apply false

    // Dependency version management
    id("com.github.ben-manes.versions") version "0.52.0"
}

// Configure all projects (including root)
allprojects {
    // Configure Java toolchain for all projects
    plugins.withType<JavaPlugin> {
        extensions.configure<JavaPluginExtension> {
            sourceCompatibility = JavaVersion.VERSION_24
            targetCompatibility = JavaVersion.VERSION_24
        }
    }

    // Configure Kotlin options for all projects
    tasks.withType<KotlinCompile>().configureEach {
        compilerOptions {
            jvmTarget.set(org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_24)
            freeCompilerArgs.addAll(
                "-Xjvm-default=all",
                "-opt-in=kotlin.RequiresOptIn"
            )
        }
    }
}

// Configure subprojects (excluding root)
subprojects {
    // Apply common configurations for Android projects
    pluginManager.withPlugin("com.android.application") {
        configureAndroidApplicationProject(this@subprojects)
    }

    pluginManager.withPlugin("com.android.library") {
        configureAndroidLibraryProject(this@subprojects)
    }
}

// Extension function to configure common Android project settings
fun configureAndroidApplicationProject(project: Project) {
    project.extensions.configure<ApplicationExtension> {
        defaultConfig {
            minSdk = 34
            compileSdk = 36

            testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"

            vectorDrawables {
                useSupportLibrary = true
            }
        }

        compileOptions {
            sourceCompatibility = JavaVersion.VERSION_24
            targetCompatibility = JavaVersion.VERSION_24
            isCoreLibraryDesugaringEnabled = true
        }

        buildFeatures {
            buildConfig = true
            viewBinding = false
            dataBinding = false
        }

        lint {
            abortOnError = false
            checkReleaseBuilds = false
        }
    }

    // Add common dependencies
    project.dependencies {
        // Core desugaring
        "coreLibraryDesugaring"(libs.desugar.jdk.libs)
    }
}

fun configureAndroidLibraryProject(project: Project) {
    project.extensions.configure<LibraryExtension> {
        defaultConfig {
            minSdk = 34
            compileSdk = 36

            testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"

            vectorDrawables {
                useSupportLibrary = true
            }
        }

        compileOptions {
            sourceCompatibility = JavaVersion.VERSION_24
            targetCompatibility = JavaVersion.VERSION_24
            isCoreLibraryDesugaringEnabled = true
        }

        buildFeatures {
            buildConfig = true
            viewBinding = false
            dataBinding = false
        }

        lint {
            abortOnError = false
            checkReleaseBuilds = false
        }
    }

    // Add common dependencies
    project.dependencies {
        // Core desugaring
        "coreLibraryDesugaring"(libs.desugar.jdk.libs)
    }
}

// Simple CI task to run API generation, lint, unit tests and assemble
tasks.register("ci") {
    group = "verification"
    description = "Run OpenAPI generation, lint, unit tests (debug), and assembleDebug"
    dependsOn(
        ":app:openApiGenerate",
        ":app:lintDebug",
        ":app:testDebugUnitTest",
        ":app:assembleDebug"
    )
}
