import org.openapitools.generator.gradle.plugin.tasks.GenerateTask

plugins {
    id("com.android.application")
    id("genesis.android.application")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
    id("com.google.devtools.ksp")
    id("org.openapi.generator")
    alias(libs.plugins.google.services)
}

android {
    namespace = "dev.aurakai.auraframefx" // Using the namespace from your convention plugin

    defaultConfig {
        // App-specific configurations that aren't in the convention plugin
        vectorDrawables.useSupportLibrary = true

        // Required for YukiHook
        ndk {
            abiFilters.addAll(listOf("arm64-v8a", "armeabi-v7a"))
        }
    }

    buildFeatures {
        // Enable features not covered in the library convention plugin
        aidl = true
    }

    compileOptions {
        // Suppress deprecation warnings for generated AIDL code
        sourceCompatibility = JavaVersion.VERSION_24
        targetCompatibility = JavaVersion.VERSION_24
    }

    tasks.withType<JavaCompile> {
        // Suppress deprecation warnings for generated code
        options.compilerArgs.addAll(
            listOf(
                "-Xlint:-deprecation",
                "-Xlint:-unchecked"
            )
        )
    }

    // Fix META-INF resource conflicts (JUnit Jupiter libraries)
    packaging {
        resources {
            excludes += "/META-INF/LICENSE.md"
            excludes += "/META-INF/LICENSE-notice.md"
        }
    }

    testOptions {
        unitTests.all { it.useJUnitPlatform() }
    }

    // Register generated OpenAPI sources
    sourceSets["main"].java.srcDir("$layout.builddirectory/generated/source/openapi/src/main/kotlin")
}

// Configure OpenAPI generation task provided by the plugin
    tasks.named<GenerateTask>("openApiGenerate") {
        generatorName.set("kotlin")
        library.set("jvm-retrofit2")

        // Spec in the app module
        inputSpec.set(file("api/cerebralCortex-3.0.yml").absolutePath)
        outputDir.set("$layout.buildDirectory/generated/source/openapi")

        // Package names under the app namespace
        packageName.set("dev.aurakai.auraframefx.api")
        apiPackage.set("dev.aurakai.auraframefx.api.apis")
        modelPackage.set("dev.aurakai.auraframefx.api.models")
        invokerPackage.set("dev.aurakai.auraframefx.api.client")

        // Generate only APIs and models
        globalProperties.set(
            mapOf(
                "models" to "",
                "apis" to "",
                "supportingFiles" to ""
            )
        )

        // Modern config
        configOptions.set(
            mapOf(
                "useCoroutines" to "true",
                "serializationLibrary" to "kotlinx_serialization",
                "dateLibrary" to "kotlinx-datetime",
                "sourceFolder" to "src/main/kotlin",
                "enumPropertyNaming" to "UPPERCASE",
                "collectionType" to "list",
                "useTags" to "true"
            )
        )

        validateSpec.set(true)
        generateApiTests.set(false)
        generateModelTests.set(false)
        generateApiDocumentation.set(false)
        generateModelDocumentation.set(false)
    }

// Ensure code generation runs before compilation
    tasks.named("preBuild") {
        dependsOn("openApiGenerate")
    }

// Top-level dependencies (moved out of android block)
    dependencies {
        // Modules
        implementation(project(":core-module"))
        implementation(project(":feature-module"))
        implementation(project(":oracle-drive-integration"))
        implementation(project(":romtools"))
        implementation(project(":secure-comm"))
        implementation(project(":collab-canvas"))
        implementation(project(":colorblendr"))
        implementation(project(":sandbox-ui"))
        implementation(project(":datavein-oracle-native"))

        // Core Android
        implementation(libs.core.ktx)
        implementation(libs.hilt.android)
        ksp(libs.hilt.compiler)

        // Compose
        implementation(platform(libs.compose.bom))
        implementation(libs.compose.ui)
        implementation(libs.compose.ui.graphics)
        implementation(libs.compose.ui.tooling.preview)
        implementation(libs.material3)
        implementation(libs.activity.compose)
        // Compose debug tools
        debugImplementation(libs.compose.ui.tooling)
        debugImplementation(libs.compose.ui.test.manifest)
        
        implementation(libs.bundles.navigation)
        implementation(libs.bundles.lifecycle)

        // Room
        implementation(libs.bundles.room)
        ksp(libs.room.compiler)

    // Networking & Serialization
        implementation(libs.kotlinx.serialization.json)
        implementation(libs.kotlinx.datetime)
        implementation(libs.kotlin.reflect)
        implementation(libs.bundles.coroutines)
        implementation(libs.okhttp)
        implementation(libs.okhttp.logging.interceptor)
        implementation(libs.retrofit)
        implementation(libs.retrofit.kotlinx.serialization.converter)

        // Firebase
        implementation(platform(libs.firebase.bom))
        // Firebase AI Logic SDK (Gemini/Imagen via Firebase)
        implementation("com.google.firebase:firebase-ai")

        // Utilities
        implementation(libs.timber)
        implementation(libs.coil.compose)

        // Xposed & YukiHook
        val xposedApiJar = file("$rootDir/Libs/api-82.jar")
        if (xposedApiJar.exists()) {
            compileOnly(files(xposedApiJar))
        } else {
            // Fallback to Maven
            compileOnly(libs.xposed.api)
        }
        implementation(libs.yukihook.api)
        ksp(libs.yukihook.ksp)
        testImplementation(libs.bundles.testing.unit)
        androidTestImplementation(libs.bundles.testing.android)
        androidTestImplementation(platform(libs.compose.bom))

        // Desugaring
        coreLibraryDesugaring(libs.desugar.jdk.libs)
    }


