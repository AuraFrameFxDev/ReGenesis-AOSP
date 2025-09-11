// GENESIS PROTOCOL - MODULE E

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.module.e"
}

dependencies {
    implementation(project(":core-module"))
    implementation(libs.core.ktx)

    // Add module-specific dependencies here
}

tasks.register("moduleEStatus") {
    group = "dev.aurakai.auraframefx"
    doLast { println("📦 MODULE E - Ready (Java 24)") }
}
