// GENESIS PROTOCOL - MODULE D

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.module.d"
}

dependencies {
    implementation(project(":core-module"))
    implementation(libs.core.ktx)

    // Add module-specific dependencies here
}

tasks.register("moduleDStatus") {
    group = "dev.aurakai.auraframefx"
    doLast { println("📦 MODULE D - Ready (Java 24)") }
}
