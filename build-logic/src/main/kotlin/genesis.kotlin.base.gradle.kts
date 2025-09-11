// Precompiled convention plugin: genesis.kotlin.base
// Provides unified Kotlin + Java toolchain config for all modules.
@file:Suppress("UnstableApiUsage")

import org.jetbrains.kotlin.gradle.dsl.JvmTarget
import org.jetbrains.kotlin.gradle.dsl.KotlinJvmProjectExtension
import org.jetbrains.kotlin.gradle.tasks.KotlinCompile

plugins {
    kotlin("jvm")
    // We don't apply Android here; this plugin focuses purely on Kotlin/JVM toolchain & flags.
}

val desiredJvmTarget = JvmTarget.JVM_17

// Configure Kotlin JVM settings
extensions.configure<KotlinJvmProjectExtension> {
    jvmToolchain(17)

    compilerOptions {
        jvmTarget.set(desiredJvmTarget)
        freeCompilerArgs.addAll(
            "-Xcontext-parameters",
            "-Xjsr305=strict",
            "-Xjvm-default=all",
            "-opt-in=kotlin.RequiresOptIn"
        )
    }
}

// Configure all Kotlin compilation tasks
tasks.withType<KotlinCompile>().configureEach {
    compilerOptions {
        jvmTarget.set(desiredJvmTarget)
        freeCompilerArgs.addAll(
            "-Xcontext-parameters",
            "-Xjsr305=strict",
            "-Xjvm-default=all"
        )
    }
}

// Expose a simple verification task (optional)
val verifyGenesisKotlin = tasks.register("verifyGenesisKotlin") {
    group = "verification"
    description = "Print Kotlin convention plugin status"
    doLast {
        println("[genesis.kotlin.base] JVM target = ${desiredJvmTarget}")
    }
}

