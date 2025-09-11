// ==== GENESIS PROTOCOL - ANDROID LIBRARY CONVENTION ====
// Standard Android library configuration for all modules

import com.android.build.api.dsl.LibraryExtension
import org.gradle.api.JavaVersion
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.configure
import org.jetbrains.kotlin.gradle.dsl.KotlinAndroidProjectExtension

class AndroidLibraryConventionPlugin : Plugin<Project> {
    /**
     * Applies standard Android library conventions to the given Gradle project.
     *
     * Configures the project as an Android library by applying the Android library plugin,
     * setting compileSdk to 36 and defaultConfig.minSdk to 34, enabling core library
     * desugaring, and setting Java source/target compatibility to Java 24. Also adds the
     * desugar_jdk_libs:2.1.5 dependency to the project's coreLibraryDesugaring configuration.
     *
     * The method mutates the provided Project (applies plugins, configures the LibraryExtension,
     * and adds a dependency). Kotlin plugin and JVM toolchain configuration are intentionally
     * not applied here and should be handled at the project level.
     */
    override fun apply(target: Project) {
        with(target) {
            with(pluginManager) {
                apply("com.android.library")
                // Kotlin plugin should be applied at project level, not in convention plugin
            }

            extensions.configure<LibraryExtension> {
                compileSdk = 36 // Using API level 36

                defaultConfig {
                    minSdk = 34
                }

                // Ensure Java 24 compatibility for Android libraries
                compileOptions {
                    isCoreLibraryDesugaringEnabled = true
                    sourceCompatibility = JavaVersion.VERSION_24
                    targetCompatibility = JavaVersion.VERSION_24
                }
            }

            // Add desugaring dependency
            target.dependencies.add("coreLibraryDesugaring", "com.android.tools:desugar_jdk_libs:2.1.5")

            // Kotlin JVM toolchain will be configured at project level, not in convention plugin
        }
    }
}
