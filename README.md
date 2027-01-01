# BRX — BATAVIA ROLEPLAY XTREME (by Sabril) · v1.1

Prototipe game 3D open-world roleplay cyberpunk Batavia di malam hari. Satu file `brx.html` (HTML + WebGL + Three.js r158 yang di-inline, jalan offline di Chrome HP Android lanskap), plus bungkus Android WebView yang di-build otomatis jadi **APK lewat GitHub Actions**.

- **APK v1.1 (debug)**: https://github.com/sabrilhairil99-coder/brx/releases/download/v1.1/BRX-v1.1-debug.apk — 125.199.157 byte
  sha256 `7e8675625c34c0255c8572e75a1bb1d0773c5197a70b704527e967a469c831c5`
- **Web single-file v1.1**: `brx.html` (49.893.478 byte, 3 lagu inti di-embed: lobby, kota, chase)
- **Repo sumber**: https://github.com/sabrilhairil99-coder/brx — tab **Releases** punya APK + brx.html

## Yang baru di v1.1
- **Lobby 3D hidup di belakang menu utama**: mobil sport putih melaju di jalan kota malam, dikejar 2 mobil polisi dengan sirine merah-biru berkedip, 6 NPC (polisi, warga, pedagang) ikut berlari/berlari mondar-mandir, hujan, fasad gedung berjendela menyala, lampu jalan, kamera sinematik 3 shot bergantian (depan rendah, samping menyapu, trotoar). Semua tombol menu tetap berfungsi di atasnya.
- **Karakter Blender v2**: MC + 20 NPC memakai model GLB bertekstur dengan animasi jalan, lari, lompat, idle, nyetir (11 GLB di `assets/char_glb/`).
- **Kendaraan GLB bertekstur**: skyline (sport putih), police (dengan lampu sirene), taxi (dengan papan TAXI), sedan, van, truck — roda terpisah yang berputar, setir berbelok. Di kota: 6/6 model dimuat tanpa error.
- **Fasad downtown berjendela menyala** + bloom, env map, lampu kota dinamis, lampu depan mobil.
- **Soundtrack OGG orisinal**: 18 lagu (total ±108 MB) — lobby, intro, kota, chase, garage, pelabuhan, misi, 10 stasiun radio (radio bisa diganti dari ponsel).
- **Perbaikan UI lanskap 851×393**: menu 2 kolom rapat, panel CREDITS/CHARACTER/GARAGE/PROFILE/SETTINGS tidak terpotong lagi.

## Alur layar
Splash (BRX / by Sabril) → intro sinematik kamera terbang di kota malam (bisa **LEWATI >>**) → judul BRX / by Sabril → **menu utama** (latar lobby 3D): PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS → PLAY memuat dunia (spawn di Sundown).

## Kontrol
**Sentuh (HP lanskap)**
- **Joystick kiri**: jalan / setir + gas–rem saat di mobil
- **Drag di layar kanan**: putar kamera (yaw + pitch)
- **LARI** (tahan), **LOMPAT** (di mobil: rem tangan), **AKSI** (bicara NPC, masuk/turun mobil, kerja, isi bensin), **PONSEL**
- **≡** pojok kiri atas: jeda, simpan, kembali ke menu

**Keyboard (desktop)**: WASD/panah, Shift lari, Space lompat, E aksi, P ponsel, Esc jeda.

**Ponsel in-game**: Profil, Kontak, GPS/minimap, Bank Batavia (setor/tarik), Loker kerja (Kurir, Taksi, Security) + misi dengan reward, Radio (ganti lagu).

## Fitur yang berjalan (teruji Chromium headless 851×393, **0 error console**)
| Bagian | Status |
|---|---|
| Dunia | Kota malam: ±108 blok, 133 node / 240 ruas jalan terhubung, downtown, rumah, mall, kantor polisi ×2, bengkel BRX, SPBU ×3, pelabuhan, bandara; lampu jalan, langit berbintang, kabut, hujan di lobby |
| Karakter | MC Blender v2 (ganti outfit di CHARACTER), NPC prosedural/GLB, animasi jalan/lari/lompat/idle/nyetir |
| Kendaraan | 6 model GLB bertekstur, akselerasi/rem/setir/rem tangan/tabrakan, suara mesin WebAudio, masuk/turun (AKSI) |
| NPC & polisi | Pejalan kaki + trafik mengikuti graf jalan, polisi patroli, sistem wanted 0–5, mobil polisi + sirine |
| Ponsel | Kontak, GPS/minimap, saldo bank, profil, loker kerja, radio |
| Simpan | localStorage (`brx_save_v1`) |
| Audio | 18 lagu OGG; SFX WebAudio |
| Menu | Intro bisa dilewati; PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS semua membuka panel berfungsi |
| Branding | Logo BRX + "by Sabril" di splash, intro, menu, ikon aplikasi |

## Isi APK v1.1 (`id.brx.game`, versionName 1.1, versionCode 2, minSdk 24, targetSdk 34, debug-signed)
- `assets/brx.html` — 49.058.783 byte (edisi APK: model, vendor, dan 3 lagu inti di-embed)
- `assets/audio/*.ogg` — 15 lagu eksternal (±92 MB) yang dirujuk lewat `BRX_MUSIC_EXT`
- Ikon adaptive + splash key art, WebView offline penuh (`file:///android_asset/brx.html`), `sensorLandscape`, layar tetap nyala

## Yang belum / batasan (jujur)
- **Belum diuji di HP fisik.** Verifikasi hanya di Chromium headless (SwiftShader) 851×393 + build Gradle sukses. Jalur audio eksternal di APK (`audio/*.ogg` dari WebView) belum bisa dibuktikan bunyi di perangkat — karena itu 3 lagu inti tetap di-embed sebagai pengaman (kalau file eksternal gagal, lagu inti tetap jalan).
- **Model kendaraan bukan buatan Blender.** Dibuat generator Python murni `tools/gen_veh_glb.py` (mesh + atlas tekstur PNG ditanam di GLB). Bentuknya low-poly bergaya, bukan model high-detail.
- **APK debug build**, bukan release Play Store.
- `radio_harbor` dibuang (hasil render senyap/rusak); tersisa 18 lagu yang lolos cek volume.
- Belum ada multiplayer/backend; bank, polisi, NPC semuanya lokal.
- Kompilasi native Unity/Unreal atau Blender-ke-APK tidak dilakukan di sini (tidak ada toolchain-nya).

## Build ulang
Sumber: `src/` (modul JS `a_engine … g_audio, f_veh, f_lobby`, `style.css`, `ui.html`), `vendor/`, `assets/`, `tools/`, `build.mjs`.

```bash
node build.mjs                 # FULL: semua 18 lagu di-embed (±174 MB)
BRX_WEB=1 node build.mjs       # web single-file: 3 lagu inti (49,9 MB)
BRX_EXT=1 node build.mjs       # edisi APK: 3 lagu inti + rujukan audio/*.ogg
BRX_DEV=1 node build.mjs       # uji cepat: hanya lobby_chase di-embed
```
Repo Android menyimpan aset besar sebagai potongan 4 MB (`android/payload/`, `web_parts/`); workflow GitHub Actions merakit ulang lalu `gradle assembleDebug`, verifikasi APK, dan mempublikasikan Release `v1.1`.

## Bungkus sendiri jadi APK
- **Cara repo ini (WebView wrapper)**: `android/app/src/main/assets/{brx.html,audio/}` → `gradle assembleDebug`. MainActivity: WebView + `setJavaScriptEnabled`, `setDomStorageEnabled`, `setMediaPlaybackRequiresUserGesture(false)`.
- **Capacitor**: `npm i @capacitor/core @capacitor/cli @capacitor/android` → `npx cap init BRX id.brx.game --web-dir www` → taruh `brx.html` sebagai `www/index.html` → `npx cap add android` → `npx cap open android` / `npx cap sync && gradle assembleDebug`.
- **Cordova**: `cordova create brx id.brx.game BRX` → `www/index.html` → `cordova platform add android` → `cordova build android`.
