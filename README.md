# XKwbdllb1947

## Givemotion Studio — DIEMON TV

A dedicated Givemotion workspace for the DIEMON TV cinematic boot ident. The composition is a 12-second, 1920×1080 broadcast-style reveal with a dark atmospheric environment, orbital signal portal, chrome D/play insignia, cinematic impact, DIEMON TV wordmark and Turkish broadcast-ready end hold.

### Render DIEMON TV
1. Open **Actions** → **Render video**.
2. Select branch **feat/diemon-tv-cinematic-boot** in the **Run workflow** branch selector.
3. Keep composition as `video/video.html`.
4. Choose **high** quality and **30 fps**.
5. Start the workflow. When it finishes, download the `diemon-tv-cinematic-boot` artifact from the run page.

### Optional local setup
Requires Node.js 20+, FFmpeg and Chrome.

```bash
npm install --no-save givemotion@0.1.9
npx givemotion install
npx givemotion doctor
npx givemotion check video/video.html
npx givemotion snapshot video/video.html
npx givemotion render video/video.html -o out/diemon-tv-cinematic-boot.mp4 --quality high --fps 30
```

### Workflow safety
The workflow is manually triggered, has read-only repository permissions, uses no secrets, and does not deploy to or modify another service. This repository is public: do not commit private footage, personal data, API keys, or assets you do not have permission to share.

GitHub documents standard GitHub-hosted runner usage as free for public repositories; artifact storage remains subject to account-level limits:
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://docs.github.com/en/actions/concepts/billing-and-usage
