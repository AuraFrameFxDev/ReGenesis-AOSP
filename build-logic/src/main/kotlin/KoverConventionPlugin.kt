// ==== GENESIS PROTOCOL - KOVER CONVENTION ====
// Kover is currently disabled in this project

import org.gradle.api.Plugin
import org.gradle.api.Project

class KoverConventionPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        // Kover is disabled - this is a no-op
        project.logger.lifecycle("Kover is currently disabled in this project")
    }
}
