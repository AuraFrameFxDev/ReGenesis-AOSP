# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

Repository type: Multi-module Android (Kotlin + Compose) with native (CMake/NDK), OpenAPI codegen, and a custom build-logic plugin suite. Gradle wrapper is pinned to 9.1.0-rc-3; the toolchain targets Java 24; compileSdk=36, minSdk=34.

Common commands (Unix/macOS use ./gradlew; on Windows use .\gradlew.bat)
- Build debug APK (primary):
  - ./gradlew :app:assembleDebug
- Build release APK:
  - ./gradlew :app:assembleRelease
- Install debug on a connected device/emulator:
  - ./gradlew :app:installDebug
- Build everything (all modules):
  - ./gradlew build --warning-mode all
- Android Lint (app debug variant):
  - ./gradlew :app:lintDebug
- Unit tests (examples):
  - All unit tests in app: ./gradlew :app:testDebugUnitTest
  - All unit tests in a library (replace module): ./gradlew :core-module:testDebugUnitTest
- Run a single unit test (Gradle --tests filter):
  - By class: ./gradlew :app:testDebugUnitTest --tests "dev.aurakai.auraframefx.BuildScriptsValidationTest"
  - By method: ./gradlew :app:testDebugUnitTest --tests "dev.aurakai.auraframefx.BuildScriptsValidationTest.testName"
- Instrumented tests (requires device):
  - All: ./gradlew :app:connectedDebugAndroidTest
  - Single class: ./gradlew :app:connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=dev.aurakai.auraframefx.ColorsResourceTest
- OpenAPI client generation (app; also wired into preBuild):
  - ./gradlew :app:openApiGenerate
- CI-style aggregate (runs OpenAPI gen + lint + unit tests + assemble):
  - ./gradlew ci
- Clean and cache maintenance:
  - Standard clean: ./gradlew clean
  - Nuclear clean (requires confirmation):
    - ./gradlew nuclearClean -PnuclearConfirm=yes
    - Optional flags: -PretainIde=true -Paggressive=true
  - Clear Gradle caches: ./gradlew clearGradleCache
- Python AI backend tests (optional component under app/ai_backend):
  - pip install -r app/ai_backend/requirements.txt
  - python -m unittest app.ai_backend.test_genesis_connector -v

Big-picture architecture and build system
- build-logic/ (convention plugins)
  - Centralizes Android + Kotlin configuration and shared tasks across modules.
  - Key plugin IDs used by modules:
    - genesis.android.application, genesis.android.library, genesis.android.hilt, genesis.kotlin.serialization, genesis.android.compose, genesis.openapi
  - OpenAPIConventionPlugin registers openApiGenerate and wires it before preBuild; also adds cleanApiGeneration.
  - AndroidApplication/Library conventions enforce Java 24, compileSdk 36, coreLibraryDesugaring, and standard lint defaults.
- Gradle configuration (root)
  - settings.gradle.kts includes all modules; repositories configured for Google, Maven Central, JetBrains Kotlin dev/bootstrap, AndroidX snapshot, JitPack, and YukiHook-related repos.
  - gradle/libs.versions.toml manages plugin/library versions (AGP 9.0.0-alpha02, Kotlin 2.2.20-RC2, KSP 2.2.20-RC2-2.0.2, Compose via BOM, Hilt, etc.).
  - Root build.gradle.kts exposes a ci task that depends on :app:openApiGenerate, :app:lintDebug, :app:testDebugUnitTest, :app:assembleDebug.
- Modules (selected roles)
  - app/: main Android application. Applies OpenAPI generator; preBuild depends on openApiGenerate; enables AIDL as needed; uses Hilt/Compose; depends on most feature/core modules.
  - core-module/: shared foundation, DI, common utilities.
  - secure-comm/: cryptographic operations; has native bits (CMake) and Java 24 configuration.
  - datavein-oracle-native/: native/NDK component (CMake 3.31.6); Android Lint baseline present; composes with UI libraries but focuses on native pipeline.
  - romtools/: system operations; defines copy/verify tasks and adds verifyRomTools to build.
  - collab-canvas/: collaboration canvas; integrates YukiHook where available.
  - oracle-drive-integration/: storage/sync layer integration.
  - Additional modules include feature-module, sandbox-ui, colorblendr, benchmark, screenshot-tests, and modules a–f.
- Hooking/Xposed integration
  - YukiHookAPI and Xposed API 82 are used where needed; several modules prefer a local JAR at Libs/api-82.jar and fall back to Maven if missing.
- Native/NDK
  - secure-comm and datavein-oracle-native use externalNativeBuild with module-scoped CMakeLists.txt.
- OpenAPI contract and codegen
  - Primary spec: app/api/cerebralCortex-3.0.yml; generated sources are added to the app’s source sets under build/generated/source/openapi.

Practical notes drawn from repo docs and CI
- Use the provided Gradle wrapper (gradle/wrapper/gradle-wrapper.properties → 9.1.0-rc-3). Toolchains auto-provision Java 24; Android Studio latest is recommended.
- GitHub Actions “Build APK” uses :app:assembleDebug and uploads the APK artifact. The general “CI” workflow validates Gradle version and runs OpenAPI generation and a lightweight health check; locally, prefer ./gradlew ci.
- Lint: Android Lint tasks are available per-module/variant (e.g., :app:lintDebug). A detekt convention exists in build-logic but is not applied across modules by default in this repo—use Android Lint as the primary static analysis entry point unless detekt is explicitly enabled later.

Key sources in this repo
- README.md → Quick start (build commands, prerequisites) and project overview.
- BUILD.md → Detailed build/architecture strategy, module topology, and recommended tasks (align local usage with tasks that actually exist: :app:openApiGenerate, :app:lintDebug, :app:testDebugUnitTest, :app:assembleDebug, nuclearClean, clearGradleCache, ci).
- .github/workflows/ → Examples of how CI builds the project (:app:assembleDebug) and validates the wrapper.
- build-logic/src/main/kotlin/*.kt → Convention plugin implementations that define how modules are configured and where OpenAPI code is generated.

If this file needs updates in the future
- Keep commands aligned to real Gradle tasks present in the repo. Prefer module-qualified tasks (e.g., :app:...) to avoid ambiguity.
- If detekt/spotless/dokka are enabled repo-wide later, add the corresponding commands here; until then, avoid listing them as primary flows.

