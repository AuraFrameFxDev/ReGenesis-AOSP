plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}
android {
    namespace = "dev.aurakai.auraframefx.core"
    compileSdk = 36

    // Fix duplicate class and resource conflicts
    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
            excludes += "/META-INF/LICENSE.md"
            excludes += "/META-INF/LICENSE-notice.md"
            excludes += "/META-INF/NOTICE.md"
            excludes += "/META-INF/ASL2.0"
            excludes += "/META-INF/LGPL2.1"
        }
    }

    defaultConfig {
        minSdk = 34

        // Required for YukiHook
        ndk {
            abiFilters.addAll(listOf("arm64-v8a", "armeabi-v7a"))
        }
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
        consumerProguardFiles("consumer-rules.pro")
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
        }
    }
    buildFeatures {
        // Only enable what’s required; remove renderScript/shaders
        buildConfig = true
        compose = true
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_24
        targetCompatibility = JavaVersion.VERSION_24
    }

}
dependencies {
    // Desugaring

    // Xposed / YukiHook (prefer local JARs if present; otherwise use Maven)
    val api82Jar = rootProject.file("Libs/api-82.jar")
    if (api82Jar.exists()) {
        compileOnly(files(api82Jar))
    } else {
        // Fallback to Maven (may not be available in public repos)
        compileOnly(libs.xposed.api)
    }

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
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // implementation(libs.mockk.core)
    // Coroutines
    implementation(libs.kotlinx.coroutines.core)
    implementation(libs.kotlinx.coroutines.android)
    implementation(libs.kotlinx.serialization.json)
    
    // OAuth dependencies for OpenAPI generated code - FIX DUPLICATE CLASSES
    // Exclude transitive common dependency to prevent duplicate classes
    implementation(libs.oltu.oauth2.client) {
        exclude(group = "org.apache.oltu.oauth2", module = "org.apache.oltu.oauth2.common")
    }
    // Note: Client library contains common classes internally, excluding transitive common dependency

    // Networking
    implementation(libs.retrofit)
    implementation(libs.okhttp)
    implementation(libs.okhttp.logging.interceptor)
    implementation(libs.retrofit.converter.scalars)
    implementation(libs.retrofit.converter.gson)

    // Firebase
    // Firebase removed - only needed in app module
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // implementation(libs.mockk.core)
    // UI / Utils
    // Testing
    testImplementation(libs.junit)
    // TODO: Re-enable when MockK 1.14.6 becomes available
    // testImplementation(libs.mockk.core)
    androidTestImplementation(libs.androidx.test.ext.junit)
    androidTestImplementation(libs.espresso.core)
    androidTestImplementation(platform(libs.compose.bom))
    androidTestImplementation(libs.compose.ui.test.manifest)

    // Debug
    debugImplementation(libs.compose.ui.tooling)
    debugImplementation(libs.compose.ui.tooling.preview)

}

// Status task
tasks.register("coreModuleStatus") {
    group = "dev.aurakai.auraframefx"
    description = "Show core module status"

    doLast {
        println("🏗️  CORE MODULE STATUS")
        println("=".repeat(40))
        println("🔧 Namespace: ${android.namespace}")
        println("📱 SDK: ${android.compileSdk}")
        println("🎨 Compose: ✅ Enabled")
        println(
            "🔗 API Generation: ${
                if (rootProject.file("app/api/unified-aegenesis-api.yml")
                        .exists()
                ) "✅ Enabled" else "❌ No spec"
            }"
        )
        println("✨ Status: Core Foundation Ready with Convention Plugins!")
    }
}
