// ==== GENESIS PROTOCOL - ANDROID COMPOSE CONVENTION ====
// Compose-enabled Android library configuration

package dev.genesis.android

import com.android.build.api.dsl.ApplicationExtension
import com.android.build.api.dsl.LibraryExtension
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.configure

class AndroidComposeConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) {
        with(target) {
            // Enable compose build feature depending on module type (no external plugin application)
            when {
                plugins.hasPlugin("com.android.application") -> {
                    extensions.configure<ApplicationExtension> {
                        buildFeatures { compose = true }
                    }
                }
                plugins.hasPlugin("com.android.library") -> {
                    extensions.configure<LibraryExtension> {
                        buildFeatures { compose = true }
                    }
                }
                else -> {
                    logger.warn("[genesis.android.compose] Android plugin not yet applied; ensure this plugin is used only after android application or library plugin.")
                }
            }
        }
    }
}
