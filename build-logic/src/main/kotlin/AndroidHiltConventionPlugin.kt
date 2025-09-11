package com.genesis

import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.dependencies

/**
 * Convention plugin for setting up Hilt in an Android application or library module.
 *
 * Ensures Hilt is only applied AFTER the Android plugin (application or library) is present,
 * to avoid "Android BaseExtension not found" errors under AGP 9.
 */
class AndroidHiltConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) {
        with(target) {
            fun configureHilt() {
                // Apply Hilt plugin once Android plugin is present
                pluginManager.apply("com.google.dagger.hilt.android")
                // Apply KSP (used by Hilt and other processors like Room)
                pluginManager.apply("com.google.devtools.ksp")

                // Dependencies
                dependencies {
                    // Hilt Core
                    add("implementation", "com.google.dagger:hilt-android:2.57.1")
                    add("ksp", "com.google.dagger:hilt-compiler:2.57.1")

                    // Hilt Testing
                    add("testImplementation", "com.google.dagger:hilt-android-testing:2.57.1")
                    add("kspTest", "com.google.dagger:hilt-compiler:2.57.1")

                    add("androidTestImplementation", "com.google.dagger:hilt-android-testing:2.57.1")
                    add("kspAndroidTest", "com.google.dagger:hilt-compiler:2.57.1")
                }
            }

            // Defer Hilt application until Android plugin is present
            pluginManager.withPlugin("com.android.application") { configureHilt() }
            pluginManager.withPlugin("com.android.library") { configureHilt() }
        }
    }
}
