# Cam Pro (Android starter project)

## GitHub mobile upload
1. Extract this ZIP on your phone.
2. Open your GitHub repository `AntiReflectionV6` (or create a new repository named `CamPro`).
3. Upload the CONTENTS of this extracted folder to the repository root. Do not upload only the ZIP.
4. Preserve the `.github/workflows/android.yml` path. If your file picker hides dot-folders, upload the workflow separately using GitHub's Create new file page and paste its contents from this file.
5. Commit the files. Open Actions > Build Cam Pro APK. The workflow also starts automatically after a push to main.
6. When the run completes successfully, open the run and download the `CamPro-debug-apk` artifact.

## Current implemented features
- CameraX live camera preview.
- Sequential exposure-bracket capture using the device's supported exposure compensation range (approximately -2, 0, +2 EV where supported).
- Saves the three JPEGs to Pictures/CamPro.
- Cam Pro app label and adaptive launcher icon resources.

## Important limitations
This is a starter build, not a finished professional camera. It does not yet perform in-app HDR fusion, AI reflection removal, live reflection removal, manual ISO/shutter controls, or guaranteed glare elimination. The Python script in `python/` is an offline experimental exposure-fusion example and is not connected to the Android app yet. Camera capabilities vary by phone. Build and test on the target device before relying on it.
