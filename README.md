# Blog GitHub Pages (Jekyll) - tampilan template Viomagz

Repo ini sudah memakai CSS, struktur HTML (header, menu, menu sticky, menu mobile, pencarian, dark mode,
tombol ke atas, infinite scroll) dan JavaScript dari template Blogger Anda.

## Langkah cepat
1. Buat repo baru di GitHub, unggah SEMUA isi folder ini (termasuk folder berawalan `_` dan file `.gitignore`).
2. Settings -> Pages -> Deploy from a branch -> `main` / `(root)`.
3. Edit `_config.yml`: `title`, `description`, `url`, `author`.
4. Ganti `domainanda.com` di `CNAME` dan `robots.txt` dengan domain Anda.
5. DNS registrar: A record `@` ke 185.199.108.153 / .109.153 / .110.153 / .111.153, CNAME `www` ke `usernameanda.github.io`. Lalu centang Enforce HTTPS.
6. `search.html`: ganti `CX_MILIK_ANDA` dengan ID dari https://programmablesearchengine.google.com
7. Kirim `https://domainanda.com/sitemap.xml` ke Google Search Console (sekali saja).

## Post baru
Buat file `_posts/YYYY-MM-DD-slug-judul.html`:

    ---
    layout: post
    title: "Judul artikel"
    date: 2026-12-11 14:00:00 +0700
    tags: [Opinion]
    image: /assets/img/nama-gambar.jpg   # thumbnail & gambar utama (opsional)
    ---
    <p>Paragraf pembuka...</p>
    <!--more-->
    <p>Lanjutan...</p>

URL jadi `/2026/12/slug-judul.html` (mirip Blogspot).

## Isi repo
- `assets/css/style.css` : CSS asli template (variabel sudah diisi) + tambahan kecil di bagian bawah.
- `assets/js/main.js` : JS template (menu sticky/mobile, search, dark mode, go-top, infinite scroll).
- `_data/menu.yml` : menu navigasi.
- `_posts/` : artikel dari file txt Anda (gambar hotlink dan blok galeri "wallpaper" tidak disertakan).

## Catatan
- Thumbnail tanpa `image:` memakai `assets/img/default.svg`. Pakai gambar sendiri/berlisensi.
- Test lokal (opsional): `bundle install && bundle exec jekyll serve`.
