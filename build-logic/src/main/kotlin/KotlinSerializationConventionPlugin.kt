package com.genesis

import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.dependencies

/**
 * Convention plugin for setting up Kotlin serialization in a module.
 */
class KotlinSerializationConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) {
        with(target) {
            with(pluginManager) {
                // Apply the Kotlin serialization plugin with version from the main Kotlin plugin
                apply("org.jetbrains.kotlin.plugin.serialization")
            }

            // Add the Kotlin serialization classpath
            dependencies {
                val kotlinVersion = project.properties["kotlin.version"] as? String ?: "1.9.0"
                add("implementation", "org.jetbrains.kotlin:kotlin-serialization:$kotlinVersion")
            }
        }
    }
}
