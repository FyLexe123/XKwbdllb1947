# XKwbdllb1947

## Givemotion Studio — DIEMON TV

A separate workspace for rendering Givemotion HTML compositions to MP4 with GitHub Actions. The current composition is a 10-second cinematic DIEMON TV boot animation.

### Run a render
1. Open **Actions**.
2. Select **Render video**.
3. Tap **Run workflow**.
4. Keep `video/video.html` as the composition path, choose quality and FPS, then start.
5. When the run finishes, download the `givemotion-mp4` artifact from the run page.

The composition is authored at 1920×1080, 30 fps, and 10 seconds. The supplied boot references are translated into a near-black screen, centered emblem, premium wordmark reveal, rotating signal rings and a final boot-progress hold.

### Optional local setup
Requires Node.js 20+, FFmpeg and Chrome.

```bash
npm install --no-save givemotion@0.1.9
npx givemotion install
npx givemotion doctor
npx givemotion check video/video.html
npx givemotion snapshot video/video.html
npx givemotion render video/video.html -o out/diemon-tv-boot.mp4 --quality standard --fps 30
```

### Workflow safety
The workflow is manually triggered, has read-only repository permissions, uses no secrets, and does not deploy to or modify another service. This repository is public: do not commit private footage, personal data, API keys, or assets you do not have permission to share.

GitHub documents standard GitHub-hosted runner usage as free for public repositories; artifact storage remains subject to account-level limits:
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://docs.github.com/en/actions/concepts/billing-and-usage
