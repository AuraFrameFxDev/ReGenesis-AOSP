# Firebase Multi-Module Setup - Genesis Protocol

## Overview
This document outlines the Firebase convention plugin setup for the Genesis Protocol multi-module Android project, following Firebase best practices for multi-module architecture.

## Architecture

### 1. Firebase Convention Plugin (`genesis.firebase`)
- **Location**: `build-logic/src/main/kotlin/FirebaseConventionPlugin.kt`
- **Purpose**: Centralized Firebase configuration across modules
- **Features**:
  - Applies Google Services plugin only to app modules
  - Adds Firebase BOM for version management
  - Includes common Firebase dependencies (Analytics, Crashlytics)
  - Configures Android-specific Firebase settings

### 2. Module-Specific Firebase Setup

#### App Module (`app/`)
```kotlin
plugins {
    id("genesis.android.application")
    id("genesis.firebase")  // Apply Firebase convention
    // Other plugins...
}

// google-services.json should be placed in app/ directory
```

#### Library Modules (Optional Firebase)
```kotlin
plugins {
    id("genesis.android.library")
    id("genesis.firebase")  // Only if Firebase is needed in this module
}
```

### 3. Firebase Dependencies Management

#### Version Catalog (`gradle/libs.versions.toml`)
```toml
[versions]
firebase = "34.2.0"

[libraries]
firebase-bom = { group = "com.google.firebase", name = "firebase-bom", version.ref = "firebase" }
firebase-analytics = { group = "com.google.firebase", name = "firebase-analytics-ktx", version.ref = "firebase" }
firebase-crashlytics = { group = "com.google.firebase", name = "firebase-crashlytics-ktx", version.ref = "firebase" }
```

## Best Practices Implemented

### 1. **Single google-services.json Location**
- Place `google-services.json` only in the app module
- Library modules don't need their own `google-services.json`

### 2. **Conditional Google Services Plugin Application**
- Google Services plugin applied only to application modules
- Library modules can use Firebase dependencies without the plugin

### 3. **Centralized Version Management**
- Firebase BOM manages all Firebase dependency versions
- Explicit version references in version catalog for reliability

### 4. **Module Isolation**
- Firebase dependencies only added to modules that need them
- Convention plugin allows selective Firebase integration

## Usage Examples

### Adding Firebase to a New Module
```kotlin
// In module's build.gradle.kts
plugins {
    id("genesis.android.library")
    id("genesis.firebase")  // Adds Firebase dependencies
}

// Additional Firebase services can be added manually:
dependencies {
    implementation(libs.firebase.firestore)  // If Firestore is needed
    implementation(libs.firebase.auth)       // If Auth is needed
}
```

### Module Without Firebase
```kotlin
// In module's build.gradle.kts
plugins {
    id("genesis.android.library")
    // No firebase plugin = no Firebase dependencies
}
```

## Firebase Services Available

### Core Services (Included in Convention Plugin)
- **Firebase Analytics**: User behavior tracking
- **Firebase Crashlytics**: Crash reporting and monitoring

### Additional Services (Add Manually)
- **Firebase Firestore**: NoSQL database
- **Firebase Authentication**: User authentication
- **Firebase Cloud Messaging**: Push notifications
- **Firebase Remote Config**: Feature flags and configuration

## Troubleshooting

### Common Issues
1. **Missing google-services.json**: Ensure file is in app module root
2. **Plugin conflicts**: Apply `genesis.firebase` after Android plugins
3. **Version conflicts**: Use Firebase BOM for consistent versions

### Debug Commands
```bash

## Security Considerations
- Keep `google-services.json` in version control (contains public config)
- Use Firebase App Check for production security
- Implement proper Firebase Security Rules

## Performance Optimization
- Use Firebase BOM to avoid version conflicts
- Enable multidex for apps with multiple Firebase services
- Consider lazy initialization for Firebase services not used at startup
