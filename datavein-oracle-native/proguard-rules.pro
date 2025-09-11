# ProGuard rules for datavein-oracle-native module

# Keep Oracle Drive classes
-keep class dev.aurakai.auraframefx.dataveinoraclenative.** { *; }

# Don't warn about missing test/build-time dependencies
-dontwarn edu.umd.cs.findbugs.annotations.**
-dontwarn java.lang.instrument.**
-dontwarn org.gradle.api.**
-dontwarn org.slf4j.impl.**

# Keep FindBugs annotations (if present)
-keep class edu.umd.cs.findbugs.annotations.** { *; }

# Keep MockK classes (for testing)
-keep class io.mockk.** { *; }
-dontwarn io.mockk.**

# Keep ByteBuddy classes
-keep class net.bytebuddy.** { *; }
-dontwarn net.bytebuddy.**

# Keep SLF4J classes
-keep class org.slf4j.** { *; }
-dontwarn org.slf4j.**

# Keep Kotlin coroutines
-keep class kotlin.coroutines.** { *; }
-dontwarn kotlin.coroutines.**
