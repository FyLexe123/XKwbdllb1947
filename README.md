# XKwbdllb1947

## Givemotion Studio — DIEMON TV

Minimal black-screen startup ident with a centered blue oval, white DIEMON TV wordmark, a visible animated perimeter reflection, two light sweeps and a bright optical flare. The original DIEMON TV sonic sting is mixed into the MP4.

### Render
1. Open **Actions** → **Render DIEMON TV**.
2. Select branch **fix/diemon-tv-visible-light-effects** (or the updated main branch after merge).
3. Keep composition as `video/video.html`.
4. Choose **high** quality and **60 fps**.
5. Run the workflow and download `diemon-tv-minimal-boot` from Artifacts.

Output: 1920×1080, 60 fps, 5.4 seconds, with sound.

### Optional local setup
```bash
npm install --no-save givemotion@0.1.9
npx givemotion install
npx givemotion doctor
npx givemotion check video/video.html
npx givemotion snapshot video/video.html
npx givemotion render video/video.html -o out/diemon-tv-minimal-boot.mp4 --quality high --fps 60
```
