# Add project specific ProGuard rules here.

# CRITICAL: Keep Application class to prevent ClassNotFoundException
-keep class dev.aurakai.auraframefx.AuraFrameApplication { *; }
# You can control the set of applied configuration files using the
# proguardFiles setting in build.gradle.

# If your project uses WebView with JS, uncomment the following
# and specify the fully qualified class name to the JavaScript interface
# class:
#-keepclassmembers class fqcn.of.javascript.interface.for.webview {
#   public *;
#}

# Uncomment this to preserve the line number information for
# debugging stack traces.
#-keepattributes SourceFile,LineNumberTable

# If you keep the line number information, uncomment this to
# hide the original source file name.
#-renamesourcefileattribute SourceFile

# Keep AI Agent classes (more specific)
-keep class dev.aurakai.auraframefx.ai.agents.** { *; }
-keep class dev.aurakai.auraframefx.ai.services.** { *; }

# Keep AIDL interfaces (commented out - these classes don't exist)
# -keep class dev.aurakai.oracledrive.IAuraDriveService { *; }
# -keep class dev.aurakai.oracledrive.IAuraDriveService$Stub { *; }
# -keep class dev.aurakai.oracledrive.IAuraDriveServiceCallback { *; }

# Keep Xposed hooks (more specific)
-keep class dev.aurakai.auraframefx.xposed.** { *; }

# YukiHook API (commented out - using local JAR files instead)
# -keep class com.highcapable.yukihookapi.** { *; }
# -keep class com.highcapable.yukihookapi.hook.xposed.parasitic.ParasiticMember { *; }
# -keepclassmembers class * {
#     @com.highcapable.yukihookapi.hook.param.Param *;
#     @com.highcapable.yukihookapi.hook.param.ParamContext *;
#     @com.highcapable.yukihookapi.hook.param.ParamResult *;
# }

# YukiHook entry classes (commented out - using local JAR files)
# -keep class * extends com.highcapable.yukihookapi.hook.xposed.proxy.YukiHookXposedInitProxy { *; }
# -keep class * extends com.highcapable.yukihookapi.hook.xposed.proxy.YukiHookXposedModuleProxy { *; }
# -keep class * extends com.highcapable.yukihookapi.hook.xposed.proxy.YukiHookXposedModule { *; }

# YukiHook's reflection and proxy classes (commented out - using local JAR files)
# -keep class * extends com.highcapable.yukihookapi.hook.factory.ClassFactory { *; }
# -keep class * extends com.highcapable.yukihookapi.hook.factory.ConstructorFactory { *; }
# -keep class * extends com.highcapable.yukihookapi.hook.factory.MethodFactory { *; }
# -keep class * extends com.highcapable.yukihookapi.hook.factory.FieldFactory { *; }

# Keep data classes (more specific)
-keep class dev.aurakai.auraframefx.data.database.entities.** { *; }
-keep class dev.aurakai.auraframefx.model.** { *; }



# Keep Hilt components (more specific)

# Keep Hilt components (more specific)
-keep class dagger.hilt.android.** { *; }
-keep class javax.inject.Inject { *; }
-keep class javax.inject.Singleton { *; }

# Keep Retrofit interfaces (more specific)
-keep interface dev.aurakai.auraframefx.api.** { *; }
-keep interface dev.aurakai.auraframefx.network.** { *; }

# Keep essential OkHttp classes only
-keep class okhttp3.OkHttpClient { *; }
-keep class okhttp3.Request { *; }
-keep class okhttp3.Response { *; }

# Keep Gson (essential classes only)
-keep class com.google.gson.annotations.** { *; }
# Keep Gson (essential classes only)

# Keep kotlinx.coroutines (essential classes only)
-keep class kotlinx.coroutines.CoroutineScope { *; }
-keep class kotlinx.coroutines.Job { *; }

# Keep Timber (essential classes only)
-keep class timber.log.Timber { *; }

# Keep custom exceptions
-keep class dev.aurakai.auraframefx.**Exception { *; }

# Optimization settings
-optimizations !code/simplification/arithmetic,!code/simplification/cast,!field/*,!class/merging/*
-optimizationpasses 5
-allowaccessmodification
-dontpreverify

# Keep names of classes that are referenced in AndroidManifest.xml
-keep public class * extends android.app.Activity
-keep public class * extends android.app.Application
-keep public class * extends android.app.Service
-keep public class * extends android.content.BroadcastReceiver
-keep public class * extends android.content.ContentProvider

# Remove logging in release builds
-assumenosideeffects class android.util.Log {
    public static boolean isLoggable(java.lang.String, int);
    public static int v(...);
    public static int i(...);
    public static int w(...);
    public static int d(...);
    public static int e(...);
}

-assumenosideeffects class timber.log.Timber {
    public static void v(...);
    public static void i(...);
    public static void w(...);
    public static void d(...);
    public static void e(...);
}

# Keep JUnit Jupiter classes (for R8 minification compatibility)
-keep class org.apiguardian.api.** { *; }
-keep class org.junit.jupiter.** { *; }
-keep class org.junit.platform.** { *; }

# Don't warn about missing JUnit classes in release builds
-dontwarn org.apiguardian.api.**
-dontwarn org.junit.jupiter.**
-dontwarn org.junit.platform.**

# Keep FindBugs annotations (for ByteBuddy and other libraries)
-keep class edu.umd.cs.findbugs.annotations.** { *; }
-dontwarn edu.umd.cs.findbugs.annotations.**

# Keep ByteBuddy classes
-keep class net.bytebuddy.** { *; }
-dontwarn net.bytebuddy.**

# MockK - Don't warn about missing test/instrumentation classes
-dontwarn java.lang.instrument.UnmodifiableClassException
-dontwarn io.mockk.proxy.common.transformation.**

# Gradle API - Don't warn about build-time classes
-dontwarn org.gradle.api.**
-dontwarn org.jetbrains.kotlin.gradle.plugin.**

# SLF4J - Don't warn about missing logger implementation
-dontwarn org.slf4j.impl.StaticLoggerBinder
-dontwarn org.slf4j.**
