// Apply plugins (versions via version catalog)

plugins {
    id("genesis.android.hilt")
    id("genesis.android.library")

    id("buildlogic.kotlin-common-conventions")
    id("genesis.kotlin.serialization")
}

// Configure KSP
android {
    // Enable Java 8+ API desugaring support
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_24
        targetCompatibility = JavaVersion.VERSION_24
    }

    // Enable view binding if needed
    buildFeatures {
        viewBinding = true
        compose = true
    }

}

android {
    namespace = "dev.aurakai.auraframefx.collabcanvas"
}

dependencies {
    implementation(project(":core-module"))

    // Xposed / YukiHook (prefer local JAR if present; otherwise use Maven)
    val api82Jar = rootProject.file("Libs/api-82.jar")
    if (api82Jar.exists()) {
        compileOnly(files(api82Jar))
    } else {
        compileOnly(libs.xposed.api)
    }
    implementation(libs.yukihook.api)
    ksp(libs.yukihook.ksp)
    implementation(libs.lifecycle.runtime.ktx)
    implementation(libs.lifecycle.viewmodel.compose)

    implementation(libs.core.ktx)
    implementation(platform(libs.compose.bom))
    implementation(libs.compose.ui)
    implementation(libs.compose.ui.graphics)
    implementation(libs.material3)
    implementation(libs.activity.compose)
    implementation(libs.navigation.compose)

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

    // Room
    implementation(libs.room.runtime)
    implementation(libs.room.ktx)
    ksp(libs.room.compiler)

    // Firebase
    implementation(platform(libs.firebase.bom))

    // UI / Utils
    implementation(libs.coil.compose)
    implementation(libs.timber)
    // Testing
    testImplementation(libs.junit)
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // testImplementation(libs.mockk.core)
    androidTestImplementation(libs.androidx.test.ext.junit)
    androidTestImplementation(libs.espresso.core)
    androidTestImplementation(platform(libs.compose.bom))
    androidTestImplementation(libs.compose.ui.test.manifest)
    // implementation(libs.xposed.api)  // Removed to avoid duplicate classes with local JAR files
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // implementation(libs.mockk.core)
debugImplementation(libs.compose.ui.tooling)
    debugImplementation(libs.compose.ui.tooling.preview)


}

tasks.register("collabStatus") {
    group = "dev.aurakai.auraframefx"
    doLast {
        println("COLLAB CANVAS - Ready (Java 24 toolchain, unified).")
    }
}
