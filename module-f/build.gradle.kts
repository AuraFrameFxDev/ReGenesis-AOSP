// GENESIS PROTOCOL - MODULE F

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.module.f"
}

dependencies {
    implementation(project(":core-module"))
    implementation(libs.core.ktx)

    // Add module-specific dependencies here
}

tasks.register("moduleFStatus") {
    group = "dev.aurakai.auraframefx"
    doLast { println("📦 MODULE F - Ready (Java 24)") }
}
