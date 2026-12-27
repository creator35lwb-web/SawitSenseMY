// Bahasa Malaysia strings for SawitSense.
const Map<String, String> msStrings = {
  // App
  'app_title': 'SawitSense MY',
  'app_tagline': 'Sawit Kita, Harga Kita',
  'app_subtitle': 'Penjejak Harga CPO & Isyarat OER',

  // Navigation
  // Short, because four tabs share the width of a phone (360 px).
  'nav_dashboard': 'Utama',
  'nav_calculator': 'Harga Adil',
  'nav_history': 'Sejarah Harga',
  'nav_journal': 'Jualan Saya',

  // Dashboard
  'dashboard_title': 'Papan Pemuka Harga Harian',
  'cpo_spot_price': 'Harga Semasa CPO',
  'ffb_reference': 'Harga Rujukan BTS (1% OER)',
  'per_tonne': '/tan',
  'per_1pct': '/1% OER',
  'source': 'Sumber',

  // Kesegaran data (rangka kerja etika: HIJAU <6j, AMBAR 6-12j, MERAH >12j)
  'freshness_green': 'Terkini',
  'freshness_amber': 'Agak lama',
  'freshness_red': 'Tidak terkini',
  'freshness_hint': 'Semak tarikh sebelum membandingkan dengan harga peniaga.',
  'no_data': 'Tiada data harga tersedia',
  'prices_unavailable':
      'Harga tidak dapat dimuatkan sekarang. Semak sambungan anda dan cuba lagi.',
  'retry': 'Cuba lagi',

  // Sepanduk mod indikatif (Laluan C — lihat ADR-001)
  'indicative_banner_headline':
      'Harga indikatif — bukan Harga Rujukan BTS rasmi MPOB',
  'indicative_banner_body':
      'MPOB telah mengalihkan Harga Rujukan BTS Harian ke laluan log masuk pelesen. '
      'Sementara dipulihkan, harga wilayah yang dipaparkan diterbitkan daripada harga '
      'penyelesaian CPO harian MPOC dan OER bulanan MPOB. Gunakan sebagai panduan, '
      'bukan penanda aras sah.',
  'indicative_banner_learn_more': 'Ketahui lebih lanjut (ADR-001)',
  'indicative_chip': 'Indikatif',

  // Harga panduan harian BTS MPOB, di pintu kilang (D22)
  'ffb_official_source': 'Harga panduan harian MPOB, {date}',
  // Why the price is from an earlier day (D41)
  'ffb_day_weekend':
      'MPOB tidak menerbitkan harga pada hujung minggu. Ini harga hari dagangan '
      'terakhir.',
  'ffb_day_before_noon':
      'MPOB menerbitkan harga hari ini sekitar tengah hari. Sehingga itu, ini '
      'harga hari dagangan terakhir.',
  'ffb_day_not_yet':
      'MPOB belum menerbitkan harga hari ini, atau hari ini cuti umum.',
  'ffb_day_unreadable':
      'Laman web MPOB tidak dapat dibaca buat masa ini. Ini harga terakhirnya, '
      'bersama tarikhnya.',
  'source_mpob': 'MPOB, di pintu kilang',
  'note_miri_bintulu': 'Miri dan Bintulu',
  'dealer_note':
      'Harga MPOB ialah harga di pintu kilang. Peniaga biasanya membayar kurang, '
      'untuk menampung kos pengangkutan dan margin mereka.',
  'method_link_official': 'Dari mana harga ini?',
  'method_title_official': 'Dari mana harga ini datang',
  'method_official_step1_title': 'Harga panduan harian MPOB',
  'method_official_step1_body':
      'MPOB menerbitkan harga bagi setiap 1% OER untuk setiap wilayah pada setiap '
      'hari dagangan, di pintu kilang. SawitSense memaparkannya seperti yang '
      'diterbitkan oleh MPOB.',
  'method_official_timing':
      'MPOB menerbitkan harga sekitar tengah hari pada hari dagangan. Tiada harga '
      'baharu pada hari Sabtu, Ahad atau cuti umum, jadi SawitSense memaparkan '
      'harga hari dagangan terakhir, bersama tarikhnya.',
  'method_sarawak_note': 'Harga Sarawak MPOB adalah untuk Miri dan Bintulu.',

  // Cara harga dikira (helaian kaedah), dengan pautan untuk menyemaknya
  'method_link': 'Bagaimana ia dikira?',
  'method_title': 'Bagaimana harga ini dikira',
  'method_step1_title': 'Harga per 1% OER (indikatif)',
  'method_step1_same':
      'Sama untuk semua wilayah, kerana ia datang daripada satu harga CPO nasional.',
  'method_cpo_source': 'Harga CPO: Harga Minyak Sawit Harian MPOC',
  'method_factor_source': '0.93: anggaran SawitSense yang didokumenkan (ADR-001)',
  'method_step2_title': 'Purata OER mengikut wilayah (MPOB)',
  'method_step2_note':
      'OER anda sendiri ialah gred yang diberi oleh peniaga atau kilang anda. '
      'Ini ialah purata MPOB bagi setiap wilayah.',
  'method_oer_source': 'OER: MPOB Prestasi Sawit',
  'method_oer_source_month': 'OER: MPOB Prestasi Sawit (pilih {month})',
  'method_step3_title': 'Harga adil anda',
  'method_step3_body':
      'Harga per 1% OER × OER gred anda = harga adil per tan. '
      'Kira dalam kalkulator Harga Adil.',
  'method_official_note':
      'Harga Rujukan BTS rasmi MPOB memerlukan log masuk pelesen MPOB, jadi ia '
      'tidak dapat dipautkan secara umum. Itulah sebabnya harga ini indikatif.',
  'open_data': 'Data terbuka: setiap harga yang telah diterbitkan SawitSense',
  'region_north': 'Utara',
  'region_south': 'Selatan',
  'region_central': 'Tengah',
  'region_east_coast': 'Pantai Timur',
  'region_sabah': 'Sabah',
  'region_sarawak': 'Sarawak',

  // Calculator
  'calc_title': 'Kalkulator Harga Adil',
  'calc_subtitle': 'Formula: Harga/tan = Harga_1% x OER_Gred%',
  'calc_region': 'Pilih Wilayah',
  'calc_price_1pct': 'Harga per 1% OER (RM)',
  'calc_oer': 'OER Gred (%)',
  'oer': 'OER',
  'calc_paid': 'Harga Dibayar (RM/tan) — pilihan',
  'calc_calculate': 'Kira',
  'calc_fair_price': 'Harga Adil',
  'calc_verdict': 'Keputusan',
  'calc_gap': 'Jurang',
  'calc_mill_gate_value': 'Nilai buah anda di pintu kilang (MPOB)',
  'calc_oer_step': 'Setiap 0.25% OER bernilai RM {rm} setan pada harga ini.',
  'calc_target_title': 'Sasaran untuk dirunding',
  'calc_target': 'RM {rm} setan atau lebih',
  'calc_target_note':
      'Dalam lingkungan {pct}% daripada harga di atas, yang memberi ruang kepada '
      'peniaga untuk kos pengangkutan dan margin. Ini panduan SawitSense, '
      'bukan angka MPOB.',
  'calc_short_of_target': 'Tambahan RM {rm} setan akan mencapai sasaran.',
  'calc_transport': 'Pengangkutan ditolak (RM/tan)',
  'calc_transport_tip':
      'Pilihan. Hanya jika peniaga menolaknya daripada harga di atas. '
      'Biarkan kosong jika harga sudah termasuk pengangkutan.',
  'calc_net_price':
      'RM {paid} tolak RM {transport} pengangkutan = RM {net} setan',
  'calc_pays_for': 'Harga ini bersamaan {oer}% OER',
  'calc_pays_for_avg': 'Purata kilang {region}: {avg}% OER (MPOB, {month})',
  'calc_pays_for_note':
      'Bandingkan tawaran dengan angka ini: lebih tinggi lebih baik. Ia '
      'tidak bergantung pada OER yang disebut peniaga.',
  'calc_usual':
      'Daripada Jualan Saya: {n} jualan terakhir anda secara purata '
      'bersamaan {oer}% OER.',
  'calc_usual_above':
      'Tawaran ini RM {rm} setan lebih tinggi daripada kebiasaan anda, pada '
      'harga per 1% OER ini.',
  'calc_usual_below':
      'Tawaran ini RM {rm} setan lebih rendah daripada kebiasaan anda, pada '
      'harga per 1% OER ini.',
  'calc_usual_same': 'Tawaran ini hampir sama dengan kebiasaan anda.',
  'guide_link': 'Sebelum terima harga: 4 semakan',
  'guide_title': 'Sebelum anda terima harga',
  'guide_intro':
      'Empat semakan, daripada resit seorang pekebun selama sebulan: 23 '
      'jualan kepada lima peniaga.',
  'guide_1_title': 'Adakah pengangkutan sudah termasuk dalam harga?',
  'guide_1_body':
      'Ada peniaga yang memberi harga dan kemudian menolak kos pengangkutan. '
      'Ada juga yang memberi harga yang sudah termasuk pengangkutan. Contoh: '
      'RM 790 setan tolak RM 25 pengangkutan ialah RM 765, iaitu kurang '
      'daripada RM 770 yang sudah termasuk pengangkutan. Tanya dahulu, '
      'kemudian masukkan kos pengangkutan dalam kalkulator supaya ia '
      'membandingkan jumlah yang anda terima.',
  'guide_2_title': 'OER yang disebut peniaga ialah tawaran',
  'guide_2_body':
      'Dalam resit itu, setiap peniaga menulis OER yang sama bagi setiap '
      'muatan, contohnya 18%. Itu tawaran peniaga, bukan ukuran buah anda. '
      'OER yang lebih rendah membuat harga yang sama nampak lebih hampir '
      'dengan harga MPOB. Jadi bandingkan harga setan, atau OER yang '
      'bersamaan dengan harga itu, seperti yang ditunjukkan kalkulator.',
  'guide_3_title': 'Tanya peniaga kedua pada hari yang sama',
  'guide_3_body':
      'Pada hari yang sama, harga dua peniaga berbeza sehingga RM 40 setan. '
      'Bagi muatan 5 tan, itu RM 200.',
  'guide_4_title': 'Lihat sama ada harga MPOB sudah berubah',
  'guide_4_body':
      'Harga peniaga berubah RM 10 setiap kali, dan lebih perlahan daripada '
      'harga MPOB: sepanjang bulan itu harga MPOB naik tetapi harga peniaga '
      'hampir tidak berubah. Tab Sejarah Harga menunjukkan harga MPOB bagi '
      '30 hari lepas. Jika harga MPOB sudah naik tetapi harga peniaga anda '
      'belum, minta harga yang lebih tinggi.',
  'guide_limits':
      'Ini yang ditunjukkan oleh sebulan jualan seorang pekebun. Peniaga dan '
      'daerah berbeza-beza, dan SawitSense tidak menemui sebarang angka '
      'rasmi tentang berapa yang patut dibayar oleh peniaga.',
  'journal_title': 'Jurnal Jualan Saya',
  'journal_privacy':
      'Jualan anda disimpan pada telefon ini sahaja, dalam pelayar ini. '
      'SawitSense tidak dapat melihatnya, dan tiada apa-apa dihantar ke '
      'mana-mana. Eksport salinan dari semasa ke semasa: memadam data '
      'pelayar akan membuangnya.',
  'journal_not_kept':
      'Pelayar ini tidak menyimpan jurnal (tetingkap peribadi, atau storan '
      'disekat). Eksport salinan sebelum anda menutup halaman.',
  'journal_empty':
      'Belum ada jualan. Tambah satu untuk melihat perbandingan harganya '
      'dengan harga MPOB pada hari itu.',
  'journal_add': 'Tambah jualan',
  'journal_date': 'Tarikh jualan',
  'journal_tonnes': 'Berat (tan)',
  'journal_price': 'Harga (RM/tan)',
  'journal_oer': 'OER pada resit (%)',
  'journal_oer_tip': 'Pilihan. OER yang ditulis peniaga, jika ada.',
  'journal_label': 'Peniaga',
  'journal_label_tip':
      'Pilihan. Huruf yang anda pilih bagi setiap peniaga. Tiada nama '
      'disimpan.',
  'journal_dealer': 'Peniaga {label}',
  'journal_save': 'Simpan',
  'journal_cancel': 'Batal',
  'journal_summary_title': 'Semua jualan',
  'journal_summary_received': 'Diterima: RM {rm}',
  'journal_summary_count': 'Jualan: {n} · {t} tan',
  'journal_summary_average': 'Purata diterima: RM {rm} setan',
  'journal_summary_pays_for':
      'Secara purata, harga anda bersamaan {oer}% OER',
  'journal_month_total': 'Jualan: {n} · {t} tan · RM {rm}',
  'journal_sale_sum': '{t} tan × RM {kept} = RM {total}',
  'journal_sale_pays_for': 'Bersamaan {oer}% OER (MPOB {price} pada {date})',
  'journal_sale_below':
      'RM {rm} ({pct}%) di bawah nilai pintu kilang pada {oer}% OER',
  'journal_sale_above':
      'RM {rm} ({pct}%) di atas nilai pintu kilang pada {oer}% OER',
  'journal_sale_no_mpob':
      'Harga MPOB bagi hari itu tiada dalam aplikasi, jadi jualan ini tidak '
      'dapat dibandingkan.',
  'journal_delete': 'Padam',
  'journal_delete_confirm': 'Padam jualan ini?',
  'journal_delete_all': 'Padam semua',
  'journal_delete_all_confirm':
      'Padam semua jualan ({n}) daripada telefon ini? Ini tidak boleh '
      'dibatalkan. Eksport salinan dahulu jika anda mahu menyimpannya.',
  'journal_export': 'Eksport',
  'journal_import': 'Import',
  'journal_exported': 'Disimpan sebagai {file} (jualan: {n}).',
  'journal_export_failed': 'Fail tidak dapat disimpan pada peranti ini.',
  'journal_imported':
      'Jualan ditambah: {n}. Ditinggalkan: {s} (sudah ada, atau tidak dapat '
      'dibaca).',
  'journal_import_failed':
      'Fail itu tidak dapat dibaca sebagai jurnal SawitSense.',
  'journal_file_note':
      'Eksport menyimpan fail CSV yang boleh dibuka dalam Excel atau Google '
      'Sheets. Fail itu kekal di tempat anda menyimpannya; SawitSense tidak '
      'pernah menerimanya. Import membaca semula fail itu, pada telefon ini.',
  'calc_oer_tip': 'Setiap 1% OER = ~RM 42+/tan perbezaan',
  'calc_prices_unavailable':
      'Harga hari ini tidak dapat dimuatkan. Masukkan harga per 1% OER daripada '
      'resit anda atau notis MPOB.',
  'verdict_green': 'ADIL — dalam 5% penanda aras',
  'verdict_amber': 'BERHATI-HATI — 5-15% di bawah penanda aras',
  'verdict_red': 'DI BAWAH ADIL — lebih 15% di bawah penanda aras',
  'verdict_badge_green': 'HIJAU',
  'verdict_badge_amber': 'AMBAR',
  'verdict_badge_red': 'MERAH',
  'validation_required': 'Wajib diisi',
  'validation_number': 'Nombor tidak sah',

  // History
  'history_title': 'Sejarah Harga',
  'history_series_mpob': 'Harga MPOB',
  'history_series_cpo': 'Harga CPO',
  'history_ffb_subtitle':
      'Harga harian MPOB per 1% OER di pintu kilang, 30 hari lepas',
  'history_col_ffb': 'RM per 1% OER',
  'history_col_change': 'Perubahan',
  'history_ffb_note':
      'MPOB tidak menerbitkan harga pada hari Sabtu, Ahad atau cuti umum, jadi '
      'hari-hari itu tidak disenaraikan.',
  'history_subtitle': 'Trend harga semasa CPO 30 hari',
  'history_no_data': 'Tiada data sejarah tersedia lagi',
  'history_col_date': 'Tarikh',
  'history_col_cpo': 'CPO (RM/tan)',

  // Feedback
  'feedback_title': 'Maklum Balas',
  'feedback_helpful': 'Ini berguna!',
  'feedback_confusing': 'Sesuatu mengelirukan',
  'feedback_wrong': 'Harga nampak salah',
  'share_button': 'Kongsi',
  'share_title': 'Kongsi SawitSense MY',
  'share_pitch':
      'SawitSense MY: harga sawit harian percuma untuk pekebun kecil, dalam BM, '
      'English dan 中文. Setiap angka dipautkan kepada sumbernya.',
  'share_copy_link': 'Salin pautan',
  'share_link_copied': 'Pautan disalin',
  'share_email': 'E-mel',
  'share_email_subject': 'SawitSense MY · harga sawit harian',
  'feedback_form_note':
      'Membuka Borang Google yang ringkas. Tidak perlu log masuk; jangan '
      'sertakan butiran peribadi.',
  'close': 'Tutup',

  // Terkini daripada MPOB (D18)
  'mpob_updates_title': 'Terkini daripada MPOB',
  'mpob_ffb_pdf': 'Harga panduan harian BTS (PDF)',
  'mpob_news': 'Berita sawit',
  'mpob_press': 'Kenyataan media MPOB',
  'mpob_links_note': 'Di laman web MPOB, dalam BM dan bahasa Inggeris.',

  // Footer
  'footer_open_source': 'Sumber Terbuka',
  'footer_open_data': 'Data terbuka',
  'footer_github': 'Lihat di GitHub',
  'footer_disclaimer':
      'Harga untuk rujukan sahaja; semak sumber yang ditunjukkan bersama setiap '
      'harga. Bukan nasihat kewangan.',
};
