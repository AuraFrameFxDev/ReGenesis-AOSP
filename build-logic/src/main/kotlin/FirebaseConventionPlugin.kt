// ==== GENESIS PROTOCOL - FIREBASE CONVENTION PLUGIN ====
// Centralized Firebase configuration for multi-module Android project
// Based on Firebase multi-module best practices

import com.android.build.api.dsl.ApplicationExtension
import com.android.build.api.dsl.LibraryExtension
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.api.artifacts.VersionCatalogsExtension
import org.gradle.kotlin.dsl.configure
import org.gradle.kotlin.dsl.dependencies

/**
 * Firebase Convention Plugin for Genesis Protocol
 * 
 * This plugin provides centralized Firebase configuration for multi-module projects:
 * - Applies Google Services plugin conditionally (only for app modules)
 * - Adds Firebase BOM for version management
 * - Includes common Firebase dependencies (Analytics, Crashlytics)
 * - Follows Firebase multi-module best practices
 */
class FirebaseConventionPlugin : Plugin<Project> {
    /**
     * Configures the target Gradle project with Firebase defaults for app and library modules.
     *
     * Applies the Google Services plugin to Android application modules, adds the Firebase BOM
     * and common Firebase dependencies to the project, enables multidex for application modules,
     * and adds consumer ProGuard rules for library modules.
     */
    override fun apply(target: Project) {
        with(target) {
            val libs = extensions.getByType(VersionCatalogsExtension::class.java).named("libs")
            
            // Apply Google Services plugin only for application modules
            // Library modules don't need the Google Services plugin
            pluginManager.withPlugin("com.android.application") {
                pluginManager.apply("com.google.gms.google-services")
                logger.lifecycle("[genesis.firebase] Applied Google Services plugin to application module: ${project.name}")
            }
            
            // Configure Firebase dependencies for both app and library modules
            dependencies {
                // Firebase BOM for centralized version management
                add("implementation", libs.findLibrary("firebase.bom").get())
                
                // Common Firebase dependencies - using direct names since BOM manages versions
                add("implementation", "com.google.firebase:firebase-analytics-ktx")
                add("implementation", "com.google.firebase:firebase-crashlytics-ktx")
                
                logger.lifecycle("[genesis.firebase] Added Firebase dependencies to module: ${project.name}")
            }
            
            // Configure Firebase-specific Android settings if this is an Android module
            pluginManager.withPlugin("com.android.application") {
                extensions.configure<ApplicationExtension> {
                    // Firebase-specific configurations for app modules
                    defaultConfig {
                        // Enable multidex if using multiple Firebase services
                        multiDexEnabled = true
                    }
                }
            }
            
            pluginManager.withPlugin("com.android.library") {
                extensions.configure<LibraryExtension> {
                    // Firebase-specific configurations for library modules
                    defaultConfig {
                        // Consumer proguard rules for Firebase
                        consumerProguardFiles("consumer-rules.pro")
                    }
                }
            }
        }
    }
}
