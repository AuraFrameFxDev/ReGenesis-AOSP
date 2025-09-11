// ==== GENESIS PROTOCOL - SECURE COMMUNICATION MODULE ====
// Security module using convention plugins

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.securecomm"
    externalNativeBuild {
        cmake {
            path = file("src/main/cpp/CMakeLists.txt")
            version = "3.22.1"
        }
    }
}

dependencies {
    implementation(project(":core-module"))

    // ===== ANDROIDX & COMPOSE =====
    // Import the Compose BOM to manage library versions
    implementation(libs.lifecycle.runtime.ktx)
    implementation(libs.lifecycle.viewmodel.compose)
    implementation(libs.core.ktx)
    implementation(platform(libs.compose.bom))
    implementation(libs.compose.ui)
    implementation(libs.compose.ui.graphics)
    implementation(libs.material3)
    implementation(libs.activity.compose)
    implementation(libs.navigation.compose)
    implementation(libs.room.ktx)
    implementation(libs.room.runtime)
    ksp(libs.room.compiler)
    implementation(libs.mockk)
    // Coroutines
    implementation(libs.kotlinx.coroutines.core)
    implementation(libs.kotlinx.coroutines.android)
    implementation(libs.kotlinx.serialization.json)

    // Networking
    implementation(libs.retrofit)
    implementation(libs.okhttp)
    implementation(libs.okhttp.logging.interceptor)
    implementation(libs.retrofit.converter.scalars)
    implementation(libs.retrofit.converter.gson)

    // Firebase removed - only needed in app module
    
    // UI / Utils
    // Testing
    testImplementation(libs.junit)
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // testImplementation(libs.mockk.core)
    androidTestImplementation(libs.androidx.test.ext.junit)
    androidTestImplementation(libs.espresso.core)
    androidTestImplementation(platform(libs.compose.bom))
    androidTestImplementation(libs.compose.ui.test.manifest)

// ===== LIFECYCLE =====
    implementation(libs.lifecycle.runtime.ktx)
    implementation(libs.lifecycle.viewmodel.compose)

    // ===== MOCKK FOR TESTING =====
    implementation(libs.mockk)
    implementation(libs.mockk.android)

    // ===== DATABASE - ROOM =====
    implementation(libs.bundles.room)
    ksp(libs.room.compiler)

    // ===== KOTLIN & COROUTINES =====
    implementation(libs.kotlinx.serialization.json)
    implementation(libs.bundles.coroutines)

    // ===== NETWORKING =====
    implementation(libs.okhttp)
    implementation(libs.retrofit)
    implementation(libs.retrofit.converter.gson)


    // Debug
    debugImplementation(libs.compose.ui.tooling)
    debugImplementation(libs.compose.ui.tooling.preview)
    // ===== FIREBASE REMOVED =====
    // Firebase only needed in app module

    // ===== UTILITIES =====


    implementation(libs.timber)

    implementation(libs.coil.compose)

    // --- TESTING ---
    testImplementation(libs.bundles.testing.unit)
    androidTestImplementation(libs.bundles.testing.android)

    androidTestImplementation(platform(libs.compose.bom))
    // Hilt testing dependency needs to be defined in your catalog, e.g., hilt-android-testing
    // androidTestImplementation(libs.hilt.android.testing)

    // --- DEBUGGING ---

}
