# BRX — BATAVIA ROLEPLAY XTREME (by Sabril)

Prototipe 3D open-world roleplay cyberpunk. Game-nya satu file HTML+WebGL (`web/brx.html`), lalu dibungkus WebView Android offline di `android/`.

- **Game (browser)**: buka `web/brx.html` di Chrome.
- **APK**: unduh di tab **Releases** (`BRX-v1.0-debug.apk`), atau jalankan workflow **Build BRX APK** (`.github/workflows/build.yml`).
- **Build manual**: `cd android && gradle assembleDebug` → `android/app/build/outputs/apk/debug/app-debug.apk`.

Struktur:
- `web/brx.html` — game single-file (Three.js r158 inline, key art base64, offline).
- `android/` — WebView shell (`id.brx.game`), ikon adaptive/mipmap dari key art, splash key art, `assets/brx.html`.
- `tools/` — skrip build key art → ikon/hero (Pillow).

Kontrol: joystick kiri jalan/setir, drag layar kamera, tombol LOMPAT / LARI / AKSI / PONSEL. Keyboard: WASD, Shift, Space, E, P, Esc.
