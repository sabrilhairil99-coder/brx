# BRX — BATAVIA ROLEPLAY XTREME (by Sabril) · v1.3

Prototipe game 3D open-world roleplay cyberpunk Batavia di malam hari. Satu file `brx.html` (HTML + WebGL + Three.js r158 yang di-inline, jalan offline di Chrome HP Android lanskap), plus bungkus Android WebView yang di-build otomatis jadi **APK lewat GitHub Actions**.

- **APK v1.3 (debug)**: https://github.com/sabrilhairil99-coder/brx/releases/download/v1.3/BRX-v1.3-debug.apk — 126.496.229 byte
  sha256 `93b14ed8938187c4dc6949da947e1ec09dd1034b1f02f78ae4dd43994ca19e45`
- **Web single-file v1.3**: https://github.com/sabrilhairil99-coder/brx/releases/download/v1.3/brx.html — 53.098.702 byte, sha256 `090a3fc7c1b661bb2d85042cc9c5fc440509c27b45e98106754bccb89dad5373` (3 lagu inti di-embed, tanpa lagu eksternal)
- **Repo sumber**: https://github.com/sabrilhairil99-coder/brx — tab **Releases** punya APK + brx.html
- **Build CI v1.3**: GitHub Actions run `53135668889` (sukses)

## Yang baru di v1.3

### 1. Kendali kendaraan dua mode (setir + GAS / REM gaya game balap Android)
Naik mobil (AKSI di dekat pintu supir, atau saat muncul prompt **MASUK**) → HUD otomatis berganti ke mode nyetir:
- **Joystick kiri** = setir saja (kiri/kanan; sumbu atas–bawah tidak lagi jadi gas/rem).
- **GAS** bulat besar kanan-bawah (tahan = tancap gas), **REM** bulat di kiri GAS (tahan = mengerem; saat mobil berhenti lalu maju lagi tetap di gigi yang sama).
- **TURUN** (di bawah tombol KAMERA, dekat minimap) = keluar dari mobil ke sisi kiri pintu supir.
- **KAMERA** = ganti jarak kamera: Normal (1×) → Jauh (1,35×) → Dekat (0,8×).
- Tombol jalan kaki (LARI, LOMPAT, AKSI, PONSEL) **disembunyikan otomatis** saat nyetir; muncul lagi begitu turun. Keyboard desktop tetap jalan: W/S gas–rem, A/D setir, Space rem tangan, E turun.

Tata letak terverifikasi di layar 851×393 (uji sentuh CDP, bukan sekadar hitung CSS):

| Elemen | Posisi (x, y) | Ukuran | Catatan |
|---|---|---|---|
| `#stick` (setir) | 34, 267 | 108×108 | bingkai kuning saat mode nyetir |
| `#bGas` | 753, 293 | 84×84 | hijau menyala, tahan |
| `#bBrake` (REM) | 673, 305 | 68×68 | merah, tahan |
| `#bCam` (KAMERA) | 671, 66 | 54×54 | |
| `#bExitCar` (TURUN) | 671, 128 | 54×54 | |
| `#speedo` | 493, 299 | 112×84 | dipindah ke kanan mobil agar tidak menutupi bodi |
| `#mmWrap` (minimap) | 739, 62 | 104×104 | |

Hasil cek tumpang tindih otomatis: **0 pasang elemen bertabrakan, 0 elemen keluar layar** (dari 11 elemen HUD yang diukur).

### 2. Hidung GT-R R35 dirombak
`assets/veh_glb/skyline.glb` (20 prim, 408 KB) — klip depan lama dibuang, diganti kulit hidung baru yang lebih pendek dan landai (loft superellipse 9 stasiun dari kaca depan z≈1,24 ke ujung z≈2,34; tinggi turun 1,045→0,81 m; lebar 0,978→0,852 m; tepi bawah naik ke 0,40–0,57 m):
- **Lampu utama LED** (material emissive `gtr_head_led`) + **lens DRL** (`gtr_lens_drl`) menyala putih kebiruan.
- **Grille trapesium hitam** dengan slat chrome dan badge GT-R merah.
- **Intake samping** gelap + strip DRL, **splitter karbon** dengan sirip (fin).
- Karena material lampu memakai nama `head`/`lens`, sistem tabrakan `f_crash.js` ikut mengenalinya: lampu meredup/mati saat damage ≥30% dan pulih saat repair bengkel.

### 3. Garis biru di badan karakter hilang
Penyebab: `f_hifi.js` `applyRim()` memasang rim biru `0x3fd8ff` intensitas 0,85 pada material double-sided → tampak sebagai outline biru di tepi badan. Sekarang rim memakai `gl_FrontFacing` (hanya sisi depan), biru pucat `0x9fd4ff`/`0xa8d8ff`, kekuatan ±0,16, power 4. Rim pink di cat mobil juga diturunkan (0,10–0,16).

### 4. Kamera dalam mobil & kamera jalan kaki
- Chase cam mobil: jarak 5,2 m + 0,03×kecepatan (dulu 7,6 m), titik pandang 0,72×tinggi bodi (dulu 0,9×), pitch awal 0,44 dan **tidak bisa diturunkan di bawah 0,30** saat nyetir — dulu kamera bisa mendatar sampai atap menutupi hidung. Kamera boleh di-drag untuk melihat mobil dari depan/samping (putar yaw).
- Kamera jalan kaki dirapatkan 4,6 → 3,9 m (dulu karakter terlihat kecil di layar 851×393).

### 5. Splitter belakang & bumper tabrakan
Bumper bawah tambahan `f_crash.js` (kotak hitam di z = setengah panjang + 0,02) dulu selalu menempel dan menutupi bibir hidung baru → sekarang **tersembunyi sampai damage ≥55%**, baru muncul menggantung sebagai panel lepas.

### 6. APK dikunci lanskap
`AndroidManifest.xml`: `screenOrientation="portrait"` → `sensorLandscape` (nilai 6 di APK). `versionCode 4`, `versionName 1.3`.

### Bukti uji v1.3 (Chromium headless 851×393, SwiftShader)

| Uji | Hasil |
|---|---|
| Boot → intro → LEWATI → menu → PLAY | Berhasil, layar dunia 3D termuat (screenshot `brx-v1.3-*.png`) |
| Touch joystick jalan kaki | `IN.jy` = 0,83 saat knob ditarik ke atas, pemain bergerak dari z 204 → 204,2 |
| Touch **AKSI** di dekat mobil | Masuk mobil: `P.inCar` terisi, HUD `inCar` aktif, panel jalan kaki hilang |
| Tahan **GAS** | `IN.gas` true, kelas `.on` aktif, mobil melaju 0 → 1,66 m/s (headless ±4 fps, akselerasi waktu-game lebih lambat dari HP) |
| Lepas GAS | `IN.gas` false, `IN.brake` false, `IN.jx` 0 |
| Dua jari: joystick kanan + GAS | `IN.jx` +0,83, sudut mobil 0 → −0,07 rad dalam 1,8 dtk (belok kanan), kecepatan 8,64 m/s, GAS tetap aktif |
| Tahan **REM** dari 12,35 m/s | Turun ke 9,63 m/s dalam 1,5 dtk (headless), `IN.brake` false setelah dilepas |
| Tap **KAMERA** | zoom 1 → 1,35 (jarak kamera ikut melebar) |
| Tap **TURUN** | `P.inCar` null, panel GAS/REM hilang, tombol jalan kaki (grid) muncul lagi |
| Error console | **0** (8 halaman error yang dipantau kosong) |
| Versi web (`BRX_WEB=1`) | Boot → menu → PLAY → masuk mobil: 0 error, wheel GLB terdeteksi (`glb:true`) |
| APK dari CI | `id.brx.game` versionCode 4 / versionName 1.3, `screenOrientation=6` (sensorLandscape), `assets/brx.html` 52.264.007 byte (sama dengan build EXT lokal), 15 file `assets/audio/*.ogg`, sha256 APK cocok dengan digest aset rilis GitHub |

## Alur layar
Splash (BRX / by Sabril) → intro sinematik kamera terbang di kota malam (bisa **LEWATI >>**) → judul BRX / by Sabril → **menu utama** (latar lobby 3D): PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS → PLAY memuat dunia (spawn di Sundown).

## Kontrol
**Sentuh — jalan kaki (HP lanskap)**
- **Joystick kiri**: jalan (tarik ke atas = maju, kiri/kanan = arah hadap)
- **Drag di area bebas layar**: putar kamera (yaw + pitch)
- **LARI** (tahan), **LOMPAT**, **AKSI** (bicara NPC, masuk mobil, kerja, isi bensin), **PONSEL**
- **≡** pojok kiri atas: jeda, simpan, kembali ke menu

**Sentuh — di dalam mobil**
- **Joystick kiri**: setir (kiri = kiri, kanan = kanan)
- **GAS** (kanan-bawah, tahan) dan **REM** (kiri GAS, tahan)
- **KAMERA**: Normal → Jauh → Dekat; **TURUN**: keluar dari mobil
- Drag layar tetap bisa memutar kamera mengelilingi mobil

**Keyboard (desktop)**: WASD/panah, Shift lari, Space lompat/rem tangan, E aksi (masuk/turun), P ponsel, Esc jeda.

**Ponsel in-game**: Profil, Kontak, GPS/minimap, Bank Batavia (setor/tarik), Loker kerja (Kurir, Taksi, Security) + misi dengan reward, Radio (ganti lagu).

## Fitur yang berjalan (teruji Chromium headless 851×393, **0 error console**, build web & build APK)
| Bagian | Status |
|---|---|
| Dunia | Kota malam: jalan terhubung, downtown, 161 rumah, mall, kantor polisi ×2, bengkel BRX, SPBU ×3, pelabuhan, bandara; 559 lampu jalan menyala, langit berbintang, kabut, hujan |
| Karakter | MC baru (hoodie hitam, 20 bone, 7 animasi), NPC GLB, animasi jalan/lari/lompat/idle/nyetir, ganti outfit |
| Kendaraan | 6 model GLB bertekstur (GT-R skyline, police, taxi, sedan, van, truck), akselerasi/rem/setir/rem tangan, suara mesin WebAudio, masuk/turun (AKSI saat di kaki, tombol TURUN di dalam mobil), kendali dua mode: joystick setir + GAS/REM + KAMERA, tabrakan dengan efek realistis |
| NPC & polisi | Pejalan kaki + trafik mengikuti graf jalan, polisi patroli, sistem wanted 0–5, mobil polisi + sirine |
| Ponsel | Kontak, GPS/minimap, saldo bank, profil, loker kerja, radio |
| Simpan | localStorage (`brx_save_v1`) |
| Audio | 18 lagu OGG (3 inti di-embed + 15 eksternal di APK); SFX WebAudio |
| Menu | Intro bisa dilewati; PLAY, CHARACTER, GARAGE, PROFILE, SETTINGS, CREDITS semua membuka panel berfungsi |
| Branding | Logo BRX + "by Sabril" di splash, intro, menu, ikon aplikasi |

## Isi APK v1.3 (`id.brx.game`, versionName 1.3, versionCode 4, minSdk 24, targetSdk 34, debug-signed)
- `assets/brx.html` — 52.264.007 byte (edisi APK: model, vendor, dan 3 lagu inti di-embed)
- `assets/audio/*.ogg` — 15 lagu eksternal (±92 MB) yang dirujuk lewat `BRX_MUSIC_EXT`
- Ikon adaptive + splash key art, WebView offline penuh (`file:///android_asset/brx.html`), `sensorLandscape`, layar tetap nyala

## Yang belum / batasan (jujur)
- **Belum diuji di HP fisik.** Semua verifikasi lewat Chromium headless (SwiftShader) 851×393 dengan input sentuh simulasi CDP (satu & dua jari) + build Gradle di GitHub Actions. File APK (126 MB) tidak diunduh/di-install di sini; yang diverifikasi adalah log CI (isi APK, versionCode/Name, orientasi, sha256) dan digest aset rilis GitHub.
- **Kamera chase dari belakang** secara geometri selalu melihat punggung mobil; hidung baru terlihat saat kamera diputar (drag) atau di mode foto. Uji headless memakai render foto in-game untuk membuktikan bentuk hidung.
- **Garis biru** sudah hilang; masih ada sorotan rim tipis (biru keperakan/pink) di tepi baju saat kena lampu arena — itu rim shading yang disengaja dengan intensitas rendah.
- **Kecepatan di headless tidak mewakili HP**: render SwiftShader ±4–10 fps sehingga waktu-game berjalan lebih lambat. Angka akselerasi/kecepatan di tabel bukti adalah capaian di headless, bukan performa HP.
- **Jalur audio eksternal di APK** (`audio/*.ogg` di WebView) belum bisa dibuktikan bunyi di perangkat — 3 lagu inti tetap di-embed sebagai pengaman. 15 lagu lain sudah ada di dalam APK (terverifikasi ada di zip APK).
- **Model kendaraan lain** (police, taxi, sedan, van, truck) masih low-poly dari generator Python; hanya skyline GT-R yang dirombak hidungnya.
- **Penyok tabrakan** bersifat deformasi ringan + panel lepas + kaca retak, bukan simulasi soft-body penuh.
- **APK debug build**, bukan rilis Play Store. Belum ada multiplayer/backend.
- Kompilasi native Unity/Blender ke APK tidak dilakukan di sini (tidak ada toolchain-nya).

## Build ulang
Sumber: `src/` (modul JS `a0_homes, a_engine, b_city, a1_clear, c_actors, c2_npc, d_player, e_ui, f_look, f_fx, f_v2, f_veh, g_audio, f_lobby, f_homes, f_hifi, f_gfx2, f_crash`, `style.css`, `ui.html`), `vendor/`, `assets/`, `tools/`, `build.mjs`.

```bash
node build.mjs                 # FULL: semua 18 lagu di-embed (±174 MB)
BRX_WEB=1 node build.mjs       # web single-file: 3 lagu inti (53,1 MB)
BRX_EXT=1 node build.mjs       # edisi APK: 3 lagu inti + rujukan audio/*.ogg (52,3 MB)
BRX_DEV=1 node build.mjs       # uji cepat: hanya lobby_chase di-embed
```
`tools/gtr.py` membangun ulang hidung GT-R (`assets/veh_glb/skyline.glb`) dari GLB sumber.

Repo Android menyimpan aset besar sebagai potongan 4 MB (`android/payload/`, `web_parts/`); workflow GitHub Actions merakit ulang (`cat android/payload/brx.html.p* > assets/brx.html`, `cat web_parts/brx.html.p* > web/brx.html`), lalu `gradle assembleDebug`, memverifikasi APK (isi zip, aapt2 badging + orientasi, sha256), dan mempublikasikan Release `v1.3`.

Uji headless v1.3 (butuh Playwright + Chromium; skrip di `test/`):
- `node test/v13_ui.js` — boot → intro → menu → PLAY → jalan → masuk mobil lewat tombol AKSI → GAS/REM/setir dua jari/KAMERA/TURUN lewat sentuh; ukur posisi & tumpang tindih HUD; screenshot ke `/tmp/shots/v13_ui_*.png`.
- `node test/v13_photo.js` — foto hidung GT-R dari 5 sudut + karakter (mode foto, kamera bebas) ke `/tmp/shots/v13ph_*.png`.

## Bungkus sendiri jadi APK
- **Cara repo ini (WebView wrapper)**: `android/app/src/main/assets/{brx.html,audio/}` → `gradle assembleDebug`. MainActivity: WebView + `setJavaScriptEnabled`, `setDomStorageEnabled`, `setMediaPlaybackRequiresUserGesture(false)`.
- **Capacitor**: `npm i @capacitor/core @capacitor/cli @capacitor/android` → `npx cap init BRX id.brx.game --web-dir www` → taruh `brx.html` sebagai `www/index.html` → `npx cap add android` → `npx cap open android` / `npx cap sync && gradle assembleDebug`.
- **Cordova**: `cordova create brx id.brx.game BRX` → `www/index.html` → `cordova platform add android` → `cordova build android`.
