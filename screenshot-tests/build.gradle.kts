// ==== GENESIS PROTOCOL - SCREENSHOT TESTS ====
// Visual regression testing for Genesis UI components

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
    id("genesis.android.compose")
}

android {
    namespace = "dev.aurakai.auraframefx.screenshottests"
    compileSdk = 36
    defaultConfig { minSdk = 34 }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_24
        targetCompatibility = JavaVersion.VERSION_24
    }
    buildFeatures { compose = true }
}

dependencies {
    implementation(project(":core-module"))
    // ===== ANDROIDX & COMPOSE =====
    // Import the Compose BOM to manage library versions
    implementation(platform(libs.compose.bom))
    implementation(libs.compose.ui)
    implementation(libs.material3)
    implementation(libs.activity.compose)
    implementation(libs.navigation.compose)
    implementation(libs.core.ktx)
    // Compose debug tools
    debugImplementation(libs.compose.ui.tooling)
    debugImplementation(libs.compose.ui.test.manifest)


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

tasks.register("screenshotStatus") {
    group = "dev.aurakai.auraframefx"; doLast { println("📸 SCREENSHOT TESTS - Ready (Java 24)") }
}
