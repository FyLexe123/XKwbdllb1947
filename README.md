# XKwbdllb1947

## Givemotion Studio — DIEMON TV Minimal Boot

A clean, Samsung-reference-inspired DIEMON TV startup ident: pure black background, a centered blue oval, white DIEMON TV lettering, one restrained light pass and a custom original audio sting. No extra graphics or captions.

### Render
1. Open **Actions** → **Render DIEMON TV**.
2. Select branch **feat/diemon-tv-cinematic-boot**.
3. Keep composition as `video/video.html`.
4. Choose **high** quality and **60 fps** (default).
5. Run the workflow and download `diemon-tv-minimal-boot` from Artifacts.

The composition is 1920×1080 and 5.4 seconds long. The soundtrack is included in the MP4.

### Optional local setup
Requires Node.js 20+, FFmpeg and Chrome.

```bash
npm install --no-save givemotion@0.1.9
npx givemotion install
npx givemotion doctor
npx givemotion check video/video.html
npx givemotion snapshot video/video.html
npx givemotion render video/video.html -o out/diemon-tv-minimal-boot.mp4 --quality high --fps 60
```

The workflow is manually triggered, read-only, uses no secrets and does not deploy to another service. Do not commit private footage, personal data or API keys.
