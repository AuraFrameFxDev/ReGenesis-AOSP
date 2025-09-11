// GENESIS PROTOCOL - MODULE C

plugins {
    id("genesis.android.library")
    id("buildlogic.kotlin-common-conventions")
    id("genesis.android.hilt")
    id("genesis.kotlin.serialization")
}

android {
    namespace = "dev.aurakai.auraframefx.module.c"
}

dependencies {
    implementation(project(":core-module"))
    implementation(libs.core.ktx)

    // Add module-specific dependencies here
}

tasks.register("moduleCStatus") {
    group = "dev.aurakai.auraframefx"
    doLast { println("📦 MODULE C - Ready (Java 24)") }
}
