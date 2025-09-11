// AOSP-ReGenesis/build-logic/build.gradle.kts

plugins {
    `kotlin-dsl`
    `kotlin-dsl-precompiled-script-plugins`
    `maven-publish`
}

repositories {
    google()
    mavenCentral()
    gradlePluginPortal()
    // Add Kotlin dev repository for KSP
    maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/dev/") }
    // Add Maven repository for KSP releases
    maven { url = uri("https://maven.pkg.jetbrains.space/kotlin/p/kotlin/bootstrap/") }
}

group = "dev.aurakai.auraframefx.buildlogic"

gradlePlugin {
    plugins {
        // Convention plugin to configure OpenAPI generator consistently across modules
        register("genesisOpenApi") {
            id = "genesis.openapi"
            implementationClass = "OpenApiConventionPlugin"
        }

        register("androidApplication") {
            id = "genesis.android.application"
            implementationClass = "AndroidApplicationConventionPlugin"
        }
        register("androidLibrary") {
            id = "genesis.android.library"
            implementationClass = "AndroidLibraryConventionPlugin"

        }
        register("androidCompose") {
            id = "genesis.android.compose"
            implementationClass = "dev.genesis.android.AndroidComposeConventionPlugin"

        }
        register("genesis.android.hilt") {
            id = "genesis.android.hilt"
            implementationClass = "com.genesis.AndroidHiltConventionPlugin"
        }
        register("genesis.kotlin.serialization") {
            id = "genesis.kotlin.serialization"
            implementationClass = "com.genesis.KotlinSerializationConventionPlugin"
        }
        register("firebase") {
            id = "genesis.firebase"
            implementationClass = "FirebaseConventionPlugin"
        }
        // Remove direct registration of openApiGenerate task to avoid duplicate task error
        // register("openApiGenerate") { ... } // <-- Removed
        // Add other plugin registrations as needed
    }
}

// Removed configurations["functionalTestImplementation"].extendsFrom(configurations["testImplementation"])

dependencies {
    // Precompiled convention scripts use plugin classes at compile time
    compileOnly("com.android.tools.build:gradle:9.0.0-alpha02")
    compileOnly("org.jetbrains.kotlin:kotlin-gradle-plugin:2.2.20-RC2")
    compileOnly("org.jetbrains.kotlin:kotlin-serialization:2.2.20-RC2")
    compileOnly("org.jetbrains.kotlin:compose-compiler-gradle-plugin:2.2.20-RC2")
    compileOnly("com.google.dagger:hilt-android-gradle-plugin:2.57.1")
    compileOnly("org.jetbrains.dokka:dokka-gradle-plugin:1.9.20")
    compileOnly("io.gitlab.arturbosch.detekt:detekt-gradle-plugin:1.23.6")
    compileOnly("org.openapitools:openapi-generator-gradle-plugin:7.15.0")
    compileOnly("com.google.devtools.ksp:com.google.devtools.ksp.gradle.plugin:2.2.20-RC-2.0.2")
    compileOnly("com.vanniktech:gradle-maven-publish-plugin:0.25.2")
    
    // Testing - JUnit 5 (Jupiter)
    testImplementation("org.junit.jupiter:junit-jupiter-api:5.10.1")
    testImplementation("org.junit.jupiter:junit-jupiter-engine:5.10.1")
    testImplementation("org.jetbrains.kotlin:kotlin-test-junit5:2.2.20-RC2")
}

// Configure tests to use JUnit 5
tasks.withType<Test> {
    useJUnitPlatform()
}

// Handle duplicate resources
tasks.withType<Copy> {
    duplicatesStrategy = DuplicatesStrategy.INCLUDE
}

// Exclude erroneous OpenAPI plugin descriptor that shadows the real plugin
tasks.withType<ProcessResources>().configureEach {
    exclude("META-INF/gradle-plugins/org.openapi.generator.properties")
}

// Configure Java toolchain
java {
    toolchain {
        languageVersion.set(JavaLanguageVersion.of(24))
    }
}

// Configure Kotlin compilation with compilerOptions DSL
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompile>().configureEach {
    compilerOptions {
        freeCompilerArgs.addAll(
            "-Xjvm-default=all",
            "-opt-in=kotlin.RequiresOptIn",
            "-Xcontext-parameters"  // Updated from -Xcontext-receivers
        )
    }
}

