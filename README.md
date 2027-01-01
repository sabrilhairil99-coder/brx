# BRX — BATAVIA ROLEPLAY XTREME (by Sabril)

Prototipe 3D open-world roleplay cyberpunk, **single-file HTML + WebGL** (Three.js r158 di-inline, jalan offline), plus bungkus Android WebView yang sudah di-build jadi APK lewat GitHub Actions.

- **Game browser**: buka `brx.html` di Chrome (HP/desktop). Tanpa internet.
- **APK Android (debug)**: https://github.com/sabrilhairil99-coder/brx/releases/download/v1.0/BRX-v1.0-debug.apk — atau tab **Releases** repo https://github.com/sabrilhairil99-coder/brx
- **Source repo**: https://github.com/sabrilhairil99-coder/brx (`web/brx.html`, `android/`, `.github/workflows/build.yml`, `tools/make_assets.py`)

## Alur layar
Splash poster key art (BRX + by Sabril, "TAP UNTUK MULAI") → intro cinematic kamera terbang di kota malam dengan backsound WebAudio (tombol **LEWATI >>**, ~8 detik) → judul BRX / by Sabril / BATAVIA ROLEPLAY XTREME → **menu utama**: PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS (semua panel berfungsi).

## Kontrol sentuh (Android)
- **Joystick kiri**: jalan / setir + gas–rem saat di mobil
- **Drag layar kanan**: putar kamera (pitch + yaw)
- **LOMPAT** (di mobil: rem tangan), **LARI** (tahan), **AKSI** (bicara NPC, masuk/turun mobil, kerja, isi bensin), **PONSEL**
- **≡** pojok kiri atas: jeda, simpan, kembali ke menu
Keyboard desktop: WASD/panah, Shift lari, Space lompat, E aksi, P ponsel, Esc jeda.

## Fitur yang berfungsi (diverifikasi Chromium headless 393×851, 0 error console)
- **Kota Batavia malam cyberpunk**: 108 blok, 133 node / 240 ruas jalan terhubung (grid + graf), gedung downtown, rumah, mall, kantor polisi ×2, bengkel BRX, SPBU ×3, pelabuhan, bandara S.E.R.A., pantai, danau, hutan, sekolah, RS, Monas, Bank Batavia; 32 holo-billboard, lampu jalan + glow sprite, neon, kabut, hujan, langit berbintang.
- **Distrik**: Downtown, Yorktown, Southpoint, Phoria, Hamlet, Ambrosia, Sundown, Northpoint, Seaview, Vice City, Redhill Forest, Port Gellhorn, Phoria, dll. (18 POI di peta GPS).
- **Karakter MC**: manusia 3D proporsional rigged prosedural (bukan blocky), 5 outfit (hoodie hitam/putih BRX, jaket merah, kaos hitam/putih); animasi idle/jalan/lari/lompat/duduk/mengemudi/interaksi; ganti outfit di CHARACTER.
- **Kendaraan**: 5 tipe (skyline, taxi, van, sport, police), fisika akselerasi/rem/setir/rem tangan/tabrakan, suara mesin + sirine WebAudio, masuk/turun, kamera chase.
- **NPC**: pejalan kaki beranimasi + mobil trafik yang mengikuti graf jalan, polisi patroli & pursuit (sistem wanted 0–5), sirine.
- **Ponsel in-game**: Profil, Kontak, GPS/minimap, Bank Batavia (setor/tarik), Loker (Kurir Rp150.000, Taksi Rp220.000, Security Rp180.000), misi kerja dengan reward.
- **Save/load localStorage** (`brx_save_v1`), uang tunai + saldo bank, statistik.
- **Audio**: backsound intro + SFX prosedural WebAudio (tanpa file audio eksternal).
- **Branding**: key art Sabril dipakai untuk ikon aplikasi (adaptive + mipmap mdpi–xxxhdpi), splash screen Android & poster splash, hero menu; logo BRX "by Sabril" di intro & menu.
- **APK**: `id.brx.game` v1.0, minSdk 24, targetSdk 34, 984 KB, WebView offline penuh (`assets/brx.html`), ikon adaptive, splash key art, signed debug (installable, aktifkan "Install unknown apps").

## Yang belum ada / batasan (jujur)
- Ini **prototipe**, belum OAUTH/backend online: bank, polisi, dan NPC jalan semua lokal di satu halaman (tidak ada multiplayer).
- Model NPC hasil Blender (10 GLB rigged) **belum diimpor** ke game — NPC dalam game masih mesh prosedural satu keluarga bentuk; GLB disertakan terpisah untuk integrasi berikutnya.
- APK adalah **debug build** (signed debug key), bukan release Play Store; belum diuji di perangkat fisik dari sini (verifikasi: build Gradle sukses, aapt2 badging, apksigner verify, isi zip), gameplay diuji di Chromium headless ukuran layar Xiaomi.
- Performa di HP nyata belum diukur; render headless memakai SwiftShader (software) sehingga lambat — di GPU HP seharusnya jauh lebih kencang. Kualitas grafis bisa diturunkan di SETTINGS.
- Tidak ada aset eksternal selain key art milik Sabril; semua geometri/tekstur/audio dibuat prosedural di kode.
- Kompilasi native Unity/Unreal/Blender-ke-APK tidak dilakukan di sini (tidak ada toolchain-nya); APK dibuat dari Gradle di GitHub Actions.

## Cara build ulang APK
1. Otomatis: push ke `main` di repo `sabrilhairil99-coder/brx` (atau **Actions → Build BRX APK → Run workflow**). Workflow `.github/workflows/build.yml` pakai JDK 17 + Gradle 8.7 + AGP 8.5.2, lalu upload artifact `brx-debug-apk` dan update Release `v1.0`.
2. Manual di PC: `cd android && gradle assembleDebug` → `android/app/build/outputs/apk/debug/app-debug.apk`.
3. Ganti isi game: timpa `android/app/src/main/assets/brx.html` (dan `web/brx.html`), push.

## Bungkus sendiri ke APK (alternatif)
- **Capacitor**: `npm i @capacitor/core @capacitor/cli @capacitor/android` → `npx cap init BRX id.brx.game --web-dir www` → taruh `brx.html` sebagai `www/index.html` → `npx cap add android` → `npx cap sync` → `npx cap open android` → Build.
- **Cordova**: `cordova create brx id.brx.game BRX` → taruh `brx.html` di `www/index.html` → `cordova platform add android` → `cordova build android`.
- **WebView wrapper minimal** (yang dipakai di repo ini): Activity dengan `WebView.loadUrl("file:///android_asset/brx.html")`, `setJavaScriptEnabled(true)`, `setDomStorageEnabled(true)` (wajib untuk save), `setMediaPlaybackRequiresUserGesture(false)` (audio), `setLayerType(HARDWARE)`; tanpa izin INTERNET karena 100% offline.

## Model NPC Blender (by Sabril)
`brx_npc_builder.py` dijalankan di Blender 4.2 (bpy) → `brx_npc_models.blend`, 10 GLB (`police_traffic`, `taxi_driver`, `vendor`, `mechanic`, `office_worker`, `doctor`, `construction`, `security`, `courier`, `fisherman`), render Cycles 440×600 `npc_*.png` + `brx_npc_lineup.png`.
