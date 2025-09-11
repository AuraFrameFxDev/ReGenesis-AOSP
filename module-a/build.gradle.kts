// GENESIS PROTOCOL - MODULE A

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.module.a"
}

dependencies {
    implementation(project(":core-module"))
    implementation(libs.core.ktx)

    // Add module-specific dependencies here
}

tasks.register("moduleAStatus") {
    group = "dev.aurakai.auraframefx"
    doLast { println("📦 MODULE A - Ready (Java 24)") }
}
