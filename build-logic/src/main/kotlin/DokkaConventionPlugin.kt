// ==== GENESIS PROTOCOL - DOKKA CONVENTION ====
// Professional API documentation generation

import java.net.URI
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.invoke
import org.gradle.kotlin.dsl.withType
import org.jetbrains.dokka.gradle.DokkaTask

class DokkaConventionPlugin : Plugin<Project> {
    /**
     * Applies and configures the Dokka plugin for the given Gradle project.
     *
     * Configures every DokkaTask's source sets to:
     * - Add a GitHub sourceLink pointing to the project's `src` directory with line anchors.
     * - Add external documentation links for the Kotlin standard library, Android reference, and AndroidX Kotlin reference.
     * - Exclude generated Kotlin files produced in the project's build/generated directory from documentation.
     *
     * When executed in the root project, registers an aggregate `dokkaHtmlMultiModule` task that depends on each subproject's `dokkaHtml` task and logs the generated documentation location after execution.
     */
    override fun apply(target: Project) {
        with(target) {
            pluginManager.apply("org.jetbrains.dokka")

            tasks.withType<DokkaTask>().configureEach {
                dokkaSourceSets {
                    configureEach {
                        // Include source links to GitHub
                        sourceLink {
                            localDirectory.set(projectDir.resolve("src"))
                            remoteUrl.set(URI("https://github.com/AeGenesis/MemoriaOs/tree/main/${project.name}/src").toURL())
                            remoteLineSuffix.set("#L")
                        }

                        // Configure external documentation links
                        externalDocumentationLink {
                            url.set(URI("https://kotlinlang.org/api/latest/jvm/stdlib/").toURL())
                        }

                        externalDocumentationLink {
                            url.set(URI("https://developer.android.com/reference/").toURL())
                        }

                        externalDocumentationLink {
                            url.set(URI("https://developer.android.com/reference/kotlin/androidx/").toURL())
                        }

                        // Skip generated files
                        suppressedFiles.from(
                            fileTree(layout.buildDirectory.dir("generated")) {
                                include("**/*.kt")
                            }
                        )
                    }
                }
            }

            // Aggregate docs task for multi-module documentation
            if (project == rootProject) {
                tasks.register("dokkaHtmlMultiModule") {
                    group = "documentation"
                    description = "Generate HTML documentation for all modules"
                    dependsOn(subprojects.map { ":${it.name}:dokkaHtml" })

                    doLast {
                        logger.lifecycle("📚 Genesis Protocol documentation generated")
                        logger.lifecycle(
                            "📁 Location: ${
                                layout.buildDirectory.dir("dokka/htmlMultiModule").get().asFile
                            }"
                        )
                    }
                }
            }
        }
    }
}
