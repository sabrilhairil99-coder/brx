# BRX — BATAVIA ROLEPLAY XTREME (by Sabril) · v1.2

Prototipe game 3D open-world roleplay cyberpunk Batavia di malam hari. Satu file `brx.html` (HTML + WebGL + Three.js r158 yang di-inline, jalan offline di Chrome HP Android lanskap), plus bungkus Android WebView yang di-build otomatis jadi **APK lewat GitHub Actions**.

- **APK v1.2 (debug)**: https://github.com/sabrilhairil99-coder/brx/releases/download/v1.2/BRX-v1.2-debug.apk — 126.439.449 byte
  sha256 `9b7e6fd35e9b1eed5cd76200d7c8409e8b221b5b77addc78f742169e7f7cb383`
- **Web single-file v1.2**: `brx.html` — 52.945.658 byte (3 lagu inti di-embed, tanpa lagu eksternal)
- **Repo sumber**: https://github.com/sabrilhairil99-coder/brx — tab **Releases** punya APK + brx.html

## Yang baru di v1.2

### 1. Karakter utama (MC) baru
Pria kulit gelap, **buzz cut**, **hoodie hitam**, jeans, sneakers — model GLB Blender (`assets/char_glb/mc.glb`, 3,4 MB, 20.371 vertek, **20 bone**, **7 animasi**: idle, walk, run, jump, fall, duduk/nyetir, aksi). Bisa ganti outfit/warna di menu CHARACTER. 20 NPC memakai rig GLB yang sama dengan variasi warna.

### 2. Rumah modern B-12 / B-14 / B-16
Tiga varian rumah 2 lantai (GLB Blender ±355–370 KB per varian) tersebar di perumahan, dengan instancing + LOD (versi high hanya untuk yang dekat, sisanya proxy ringan). Total 161 slot rumah, 3 varian high-detail termuat.

### 3. Shader & grafis berjenjang (SETTINGS → Kualitas Grafis: Rendah / Sedang / Tinggi)
InstancedMesh (pohon, lampu jalan), material PBR (`MeshPhysicalMaterial`), pass SSAO, shadow PCFSoft, fresnel rim + subsurface trick di karakter, refleksi planar sederhana (pass render kedua), bloom/ACES grading, kabut malam, kerucut cahaya lampu jalan (volumetrik palsu). q0 = polos & paling ringan, q1 = sedang (default), q2 = semua efek.

### 4. GT-R R35 street-tuned
GLB Blender `assets/veh_glb/skyline.glb` (15.038 tris, 24 material): bodi gunmetal, grille trapesium + emblem merah, LED boomerang, wing, pelek 6-spoke, kaliper merah. Splitter depan sudah dirapikan (lebih pendek, tidak menggantung).

### 5. Perbaikan dari laporan main di HP
| Laporan | Perbaikan | Bukti uji headless (851×393) |
|---|---|---|
| **Pohon di tengah jalan** | Generator kota `b_city.js`: sel dekorasi luar kota yang jatuh di atas garis jalan dilewati (grid jalan kelipatan 64 m), lampu khusus dijauhkan dari badan jalan; ditambah sanitizer `a1_clear.js` yang menggeser pohon/tiang/kontainer yang masih menimpa jalan ke pinggir terdekat | 21 prop direlokasi; pohon tersisa 383, jarak minimum ke as jalan **12,71 m**; lampu 559, minimum **11,71 m**; **0** pohon / **0** lampu di badan jalan (batas jalur 10,2 m) |
| **Analog terbalik** | Joystick on-foot: vektor kanan diperbaiki jadi `(-cos yaw, +sin yaw)`; joystick kanan → karakter belok kanan. Setir kendaraan sudah benar untuk maju & mundur (diverifikasi) | Jalan: `jx=+1` → dx **−0,06** (kanan layar), `jx=−1` → dx **+0,08** (kiri layar). Mobil maju `jx=+1` → sudut −0,014 (kanan); mundur dengan setir kiri berputar ke kanan seperti mobil sungguhan |
| **Efek tabrakan realistis** | Modul baru `f_crash.js`: fisika sub-step anti-tembus, kecepatan turun drastis, penyok ringan (badan mobil terdeformasi + panel miring), panel/emblem lepas (debris pool), kaca retak + serpihan kaca, percikan api, asap/uap dari kap, lampu pecah/berkedip (lampu mati saat damage > 40%, nyala lagi setelah repair di bengkel), suara benturan keras, kamera getar, **damage meter** di speedometer (`RUSAK 40%`, bar memerah) | Tabrak tembok 30 m/s: `hits=1`, benturan 31,2, damage **40%**, kecepatan 30 → **−0,41 m/s**, **8 panel** lepas, HUD `RUSAK 40%`, 0 error console |

## Alur layar
Splash (BRX / by Sabril) → intro sinematik kamera terbang di kota malam (bisa **LEWATI >>**) → judul BRX / by Sabril → **menu utama** (latar lobby 3D): PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS → PLAY memuat dunia (spawn di Sundown).

## Kontrol
**Sentuh (HP lanskap)**
- **Joystick kiri**: jalan / setir + gas–rem saat di mobil (kiri = kiri, kanan = kanan)
- **Drag di layar kanan**: putar kamera (yaw + pitch)
- **LARI** (tahan), **LOMPAT** (di mobil: rem tangan), **AKSI** (bicara NPC, masuk/turun mobil, kerja, isi bensin), **PONSEL**
- **≡** pojok kiri atas: jeda, simpan, kembali ke menu

**Keyboard (desktop)**: WASD/panah, Shift lari, Space lompat, E aksi, P ponsel, Esc jeda.

**Ponsel in-game**: Profil, Kontak, GPS/minimap, Bank Batavia (setor/tarik), Loker kerja (Kurir, Taksi, Security) + misi dengan reward, Radio (ganti lagu).

## Fitur yang berjalan (teruji Chromium headless 851×393, **0 error console**, build web & build APK)
| Bagian | Status |
|---|---|
| Dunia | Kota malam: jalan terhubung, downtown, 161 rumah, mall, kantor polisi ×2, bengkel BRX, SPBU ×3, pelabuhan, bandara; 559 lampu jalan menyala, langit berbintang, kabut, hujan |
| Karakter | MC baru (hoodie hitam, 20 bone, 7 animasi), NPC GLB, animasi jalan/lari/lompat/idle/nyetir, ganti outfit |
| Kendaraan | 6 model GLB bertekstur (GT-R skyline, police, taxi, sedan, van, truck), akselerasi/rem/setir/rem tangan, suara mesin WebAudio, masuk/turun (AKSI), tabrakan dengan efek realistis |
| NPC & polisi | Pejalan kaki + trafik mengikuti graf jalan, polisi patroli, sistem wanted 0–5, mobil polisi + sirine |
| Ponsel | Kontak, GPS/minimap, saldo bank, profil, loker kerja, radio |
| Simpan | localStorage (`brx_save_v1`) |
| Audio | 18 lagu OGG (3 inti di-embed + 15 eksternal di APK); SFX WebAudio |
| Menu | Intro bisa dilewati; PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS semua membuka panel berfungsi |
| Branding | Logo BRX + "by Sabril" di splash, intro, menu, ikon aplikasi |

## Isi APK v1.2 (`id.brx.game`, versionName 1.2, versionCode 3, minSdk 24, targetSdk 34, debug-signed)
- `assets/brx.html` — 52.110.963 byte (edisi APK: model, vendor, dan 3 lagu inti di-embed)
- `assets/audio/*.ogg` — 15 lagu eksternal (±92 MB) yang dirujuk lewat `BRX_MUSIC_EXT`
- Ikon adaptive + splash key art, WebView offline penuh (`file:///android_asset/brx.html`), `sensorLandscape`, layar tetap nyala

## Yang belum / batasan (jujur)
- **Belum diuji di HP fisik.** Verifikasi hanya di Chromium headless (SwiftShader) 851×393 + build Gradle sukses di GitHub Actions. Hash APK diambil dari file `.sha256` yang dihasilkan CI; file APK (126 MB) tidak bisa diunduh ulang di sandbox untuk verifikasi silang.
- **Jalur audio eksternal di APK** (`audio/*.ogg` di WebView) belum bisa dibuktikan bunyi di perangkat — 3 lagu inti tetap di-embed sebagai pengaman.
- **Hidung GT-R** sudah dirapikan (splitter & canard) tapi bentuk dasarnya tetap loft Blender hasil skrip; belum sekelas model 3D profesional. Bukan 68k poly.
- **Penyok tabrakan** bersifat deformasi ringan + panel lepas + kaca retak, bukan simulasi bodi soft-body penuh.
- **Model kendaraan lain** masih low-poly bergaya dari generator Python `tools/gen_veh_glb.py`.
- **APK debug build**, bukan release Play Store. Belum ada multiplayer/backend.
- Kompilasi native Unity/Unreal atau Blender-ke-APK tidak dilakukan di sini (tidak ada toolchain-nya).

## Build ulang
Sumber: `src/` (modul JS `a0_homes, a_engine, b_city, a1_clear, c_actors, c2_npc, d_player, e_ui, f_look, f_fx, f_v2, f_veh, g_audio, f_lobby, f_homes, f_hifi, f_gfx2, f_crash`, `style.css`, `ui.html`), `vendor/`, `assets/`, `tools/`, `build.mjs`.

```bash
node build.mjs                 # FULL: semua 18 lagu di-embed (±174 MB)
BRX_WEB=1 node build.mjs       # web single-file: 3 lagu inti (52,9 MB)
BRX_EXT=1 node build.mjs       # edisi APK: 3 lagu inti + rujukan audio/*.ogg (52,1 MB)
BRX_DEV=1 node build.mjs       # uji cepat: hanya lobby_chase di-embed
```
Repo Android menyimpan aset besar sebagai potongan 4 MB (`android/payload/`, `web_parts/`); workflow GitHub Actions merakit ulang lalu `gradle assembleDebug`, verifikasi APK, dan mempublikasikan Release `v1.2`.

Uji cepat: `node test/v12.js` (boot → intro → menu → PLAY → cek state) dan `node test/v12b.js` (jarak prop ke jalan, arah analog, tabrakan).

## Bungkus sendiri jadi APK
- **Cara repo ini (WebView wrapper)**: `android/app/src/main/assets/{brx.html,audio/}` → `gradle assembleDebug`. MainActivity: WebView + `setJavaScriptEnabled`, `setDomStorageEnabled`, `setMediaPlaybackRequiresUserGesture(false)`.
- **Capacitor**: `npm i @capacitor/core @capacitor/cli @capacitor/android` → `npx cap init BRX id.brx.game --web-dir www` → taruh `brx.html` sebagai `www/index.html` → `npx cap add android` → `npx cap open android` / `npx cap sync && gradle assembleDebug`.
- **Cordova**: `cordova create brx id.brx.game BRX` → `www/index.html` → `cordova platform add android` → `cordova build android`.
