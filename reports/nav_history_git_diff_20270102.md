# NAV2015 — Git-style Source Diff dan Change Log

Tanggal: 2 Januari 2027. Branch: `feature/nav-history-git-diff-20270102`.

## Root cause dan solusi

History MCP sebelumnya menyimpan source C/AL asli (SHA-256), source history metadata dan analisis perubahan, tetapi belum mengeluarkan **patch source asli siap dibaca manusia**. AI masih harus menafsirkan perubahan dan dapat menyusun snippet `git diff` yang tidak identik dengan source sebenarnya.

Solusi generik `src/nav_history/source_diff.py` membaca original-source BLOB secara *read-only* dari private SQLite dua commit yang **benar-benar terindeks**; memverifikasi SHA-256 kedua sisi; menghasilkan `difflib.unified_diff` yang memiliki penanda `---`, `+++`, `@@`, dan tanda baris `-`/`+`. Tidak ada mapping pertanyaan/jawaban, object ID, nama procedure, atau nilai bisnis yang di-hardcode.

## Dua tool MCP baru

**`get_nav_source_diff`**:

- `before_commit` dan `after_commit`: commit SHA yang terindeks, bukan asumsi source terbaru.
- `object_key`: `Codeunit80`, `Table18`, dan identitas NAV kanonik yang ditemukan lewat search.
- `procedure`: opsional, memfilter source procedure tertentu (case-insensitive) dengan line number object absolut.
- `context_lines`: 0–20. `offset` + `max_chars`: paginasi bounded, `next_offset` dapat digunakan untuk merangkai patch lengkap.
- Menangani perubahan object keseluruhan, penambahan, penghapusan, tidak berubah, dan tambahan procedure; tidak mengarang diff jika kedua source identik.
- Jika byte source berbeda hanya karena EOL/encoding namun teks baris identik, kembalikan `byte_change_without_visible_hunk=true`, bukan menyatakan source sama.
- Output menyertakan SHA source sebelum/sesudah, status `source_verified`, batasan `runtime_verified=false`, `deployment_verified=false`, dan error jelas untuk snapshot/object/procedure tidak ditemukan, argumen salah, atau source rusak.

**`get_nav_change_log`**:

- Menampilkan source change log per object atau lintas object dari commit terbaru yang **diindeks**, bukan klaim Git HEAD/production.
- Baseline source pertama dikecualikan (bukan perubahan pada saat indexing).
- Menyertakan parent commit, tanggal commit, author, pesan, status perubahan, source hashes sebelum/sesudah.
- `include_diff=true` menghasilkan patch per entri bila `object_key` ditetapkan dan limit paling banyak 5; pagination tersedia.
- Tool tetap read-only dan tidak pernah mengubah database.

Contoh pemanggilan untuk AI (SHA bersifat placeholder, bukan source NAV yang benar-benar ada):

```json
{
  "before_commit": "<40-hex SHA snapshot lama>",
  "after_commit": "<40-hex SHA snapshot baru>",
  "object_key": "Codeunit80",
  "procedure": "Post",
  "context_lines": 3
}
```

Model harus menemukan commit melalui history status/search/change log dan object yang benar melalui retrieval; **tidak boleh menebak SHA**, menyalin ilustrasi diff sebagai perubahan aktual, atau menyimpulkan runtime/deployment tanpa evidence.

## Pengujian dan status

- [CI #53283218265](https://github.com/ayabenz/nav2015-agent/actions/runs/53283218265): **SUCCESS** 11 focused source diff, 7 regressions comparison historis, 2 real MCP stdio/tool discovery tests. 
- [Original-source four-snapshot #53283343191](https://github.com/ayabenz/nav2015-agent/actions/runs/53283343191): **SUCCESS, 1 E2E asli**, baseline 4.696 Datascrip object + tiga versi sintetis dengan 40 skenario (4.696 → 4.736 → 4.735 → 4.736 object); total 18.903 mapping SHA dan 4.777 versi source unik. Patch original-source diverifikasi untuk procedure yang ditambahkan, field yang ditambahkan, object dihapus lalu dibuat kembali, serta rollback ke source semula. Semua original 4.696 source BLOB tetap byte-identical, no-op replay SHA SQLite stabil.
- Belum ada bukti deployment image terbaru ke Railway staging, jadi tool baru **belum diklaim aktif** pada MCP yang sedang berjalan.
- Belum dibuat executable ZIP source baru/patch production; data simulasi tetap di namespace QA privat. Format side-by-side dan ekspor file patch tidak termasuk kontrak MCP baru saat ini; `unified_diff` sudah tersedia dan dapat disalin ke file `.diff` oleh client yang terautentikasi.

**Status fitur unified diff/change log:** ACCEPTED untuk pembacaan source statis dan integrasi MCP. **Tidak termasuk** penerimaan deploy Railway atau ketepatan penalaran akhir AI.

## Batasan penerimaan

Source diff bisa **ACCEPTED sebagai tool evidence statis** bila unit, MCP stdio dan original-source multi-snapshot integration lulus. Ini **bukan** evidence akurasi jawaban AI pada unseen questions; QA Tahap C tetap PARTIAL / NOT ACCEPTED. Tidak mengubah protected `datascrip`, source ZIP resmi, Railway production, NAV Test/Extended/Global legacy, atau mengaktifkan pipeline otomatis di branch utama.
