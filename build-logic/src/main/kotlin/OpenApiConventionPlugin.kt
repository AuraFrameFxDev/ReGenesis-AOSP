import com.android.build.api.dsl.ApplicationExtension
import com.android.build.api.dsl.LibraryExtension
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.api.tasks.Delete
import org.gradle.kotlin.dsl.register
import org.openapitools.generator.gradle.plugin.tasks.GenerateTask

class OpenApiConventionPlugin : Plugin<Project> {
    /**
     * Applies and configures the OpenAPI Generator Gradle plugin for the project.
     * 
     * Creates TWO separate generation tasks:
     * 1. openApiGenerate - Uses cerebralCortex-3.0.yml (OpenAPI 3.0 compatible)
     * 2. openApiGenerateAdvanced - Uses cerebralCortex.yml (OpenAPI 3.1 for future compatibility)
     */
    override fun apply(project: Project) {
        with(project) {
            // Apply the OpenAPI Generator plugin
            pluginManager.apply("org.openapi.generator")

            // === TASK 1: Generate from OpenAPI 3.0 compatible file (WORKING) ===
            tasks.register<GenerateTask>("openApiGenerate") {
                group = "openapi"
                description = "Generate API client from OpenAPI 3.0 compatible spec"

                // Configure the generator
                generatorName.set("kotlin")

                // Use the 3.0 compatible version that works with generator 7.15.0
                inputSpec.set(file("api/cerebralCortex-3.0.yml").absolutePath)
                outputDir.set("${layout.buildDirectory.get()}/generated/source/openapi")

                // Configure package names
                packageName.set("dev.aurakai.auraframefx.api")
                apiPackage.set("dev.aurakai.auraframefx.api")
                modelPackage.set("dev.aurakai.auraframefx.model")
                invokerPackage.set("dev.aurakai.auraframefx.client")

                // Generation options - minimize what gets generated
                skipOverwrite.set(false)
                validateSpec.set(true)
                generateApiTests.set(false)
                generateModelTests.set(false)
                generateApiDocumentation.set(false)
                generateModelDocumentation.set(false)
                
                // Only generate essential files
                globalProperties.set(
                    mapOf(
                        "models" to "",
                        "apis" to "",
                        "supportingFiles" to ""
                    )
                )

                // Updated configuration options for better Kotlin/Retrofit integration
                configOptions.set(
                    mapOf(
                        "library" to "jvm-retrofit2",
                        "useCoroutines" to "true",
                        "serializationLibrary" to "kotlinx_serialization",
                        "dateLibrary" to "kotlinx-datetime",
                        "sourceFolder" to "src/main/kotlin",
                        "enumPropertyNaming" to "UPPERCASE",
                        "collectionType" to "list",
                        "useTags" to "true",
                        "generateClientAsBean" to "false",
                        "generateApiTests" to "false",
                        "generateModelTests" to "false",
                        "generateApiDocumentation" to "false",
                        "generateModelDocumentation" to "false",
                        "generateSupportingFiles" to "false"
                    )
                )

                // Only run if the input file exists
                onlyIf {
                    file("api/cerebralCortex-3.0.yml").exists()
                }
            }

            // === TASK 2: Future-ready task for OpenAPI 3.1 (when generator supports it) ===
            tasks.register("openApiGenerateAdvanced") {
                group = "openapi"
                description = "Future task for OpenAPI 3.1 spec generation (currently disabled)"
                
                doLast {
                    if (file("api/cerebralCortex.yml").exists()) {
                        logger.warn("""
                            🚨 OpenAPI 3.1 spec detected but not yet supported by generator.
                            Using OpenAPI 3.0 compatible version for now.
                            
                            Original 3.1 spec: api/cerebralCortex.yml
                            Compatible 3.0 spec: api/cerebralCortex-3.0.yml
                            
                            When OpenAPI Generator adds 3.1 support, this task will be activated.
                        """.trimIndent())
                    } else {
                        logger.info("No OpenAPI 3.1 spec found - this is expected for now.")
                    }
                }
            }

            // Add generated sources to Android source sets
            project.plugins.withId("com.android.library") {
                val android = extensions.getByName("android") as LibraryExtension
                android.sourceSets.getByName("main").kotlin.srcDir("${layout.buildDirectory.get()}/generated/source/openapi/src/main/kotlin")
            }
            
            project.plugins.withId("com.android.application") {
                val android = extensions.getByName("android") as ApplicationExtension
                android.sourceSets.getByName("main").kotlin.srcDir("${layout.buildDirectory.get()}/generated/source/openapi/src/main/kotlin")
            }

            // Register clean task for generated files
            tasks.register<Delete>("cleanApiGeneration") {
                group = "build"
                description = "Clean generated API files"
                delete(layout.buildDirectory.dir("generated/source/openapi"))
            }

            // Wire generation before preBuild if it exists (Android modules)
            tasks.findByName("preBuild")?.let { _ ->
                tasks.named("preBuild").configure {
                    dependsOn("openApiGenerate")
                }
            }

            // Make clean task depend on our clean task
            tasks.named("clean").configure {
                dependsOn("cleanApiGeneration")
            }
        }
    }
}
