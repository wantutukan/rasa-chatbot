-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Jun 01, 2026 at 12:33 PM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `chatbot`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin_users`
--

CREATE TABLE `admin_users` (
  `id` int NOT NULL,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `admin_users`
--

INSERT INTO `admin_users` (`id`, `username`, `password`, `created_at`) VALUES
(1, 'admin', '123', '2026-05-19 16:14:25');

-- --------------------------------------------------------

--
-- Table structure for table `aktivitas`
--

CREATE TABLE `aktivitas` (
  `id` int NOT NULL,
  `judul` varchar(255) NOT NULL,
  `deskripsi` text,
  `tanggal` datetime NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `silabus_id` int DEFAULT NULL,
  `konsultasi_id` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `aktivitas`
--

INSERT INTO `aktivitas` (`id`, `judul`, `deskripsi`, `tanggal`, `created_at`, `updated_at`, `silabus_id`, `konsultasi_id`) VALUES
(1, ' pendaftaran untuk kursus melalui Tamu.', 'Enrollment window for course access via Guest.', '2025-07-27 00:00:00', '2026-05-20 20:48:38', '2026-05-20 21:05:55', 1, 1),
(2, 'pendaftaran untuk akses kursus Manual.', 'Enrollment window for course access via Manual.', '2025-07-27 00:00:00', '2026-05-20 20:48:38', '2026-05-20 21:06:40', 1, 1),
(3, ' pendaftaran untuk akses kursus melalui Self', 'Enrollment window for course access via Self.', '2025-07-27 00:00:00', '2026-05-20 20:48:38', '2026-05-20 21:07:25', 1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `chat_logs`
--

CREATE TABLE `chat_logs` (
  `id` int NOT NULL,
  `user_message` text,
  `bot_response` text,
  `intent` varchar(100) DEFAULT NULL,
  `confidence` float DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `response_time` float DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `chat_logs`
--

INSERT INTO `chat_logs` (`id`, `user_message`, `bot_response`, `intent`, `confidence`, `created_at`, `response_time`) VALUES
(1, 'kenapa ayam bisa berbicara', 'Maaf, saya belum memahami pertanyaan itu 😊', 'nlu_fallback', 0.997577, '2026-05-19 18:05:29', NULL),
(2, 'kesehatan', 'Belum ada konsultasi tersedia.', 'pilih_topik', 0.99887, '2026-05-20 20:31:11', NULL),
(3, 'saya ingin konsultasi kesehatan', 'Belum ada konsultasi tersedia.', 'pilih_topik', 0.998974, '2026-05-20 20:31:28', NULL),
(4, 'konsultasi karir', 'Maaf, konsultasi karir belum tersedia 😊', 'pilih_topik', 0.906825, '2026-05-20 20:31:43', NULL),
(5, 'kejiwaan', 'Maaf, saya belum memahami pertanyaan itu 😊', 'nlu_fallback', 0.85, '2026-05-20 20:32:02', NULL),
(6, 'kesehatan', 'Belum ada konsultasi tersedia.', 'pilih_topik', 0.99887, '2026-05-20 20:33:55', NULL),
(7, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1. \n2. \n3. \n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 20:49:15', NULL),
(8, '1', '\n📌 \n\n📅 Tanggal:\n2025-07-27 00:00:00\n\n📚 Mata Kuliah:\nKonsultasi Kesehatan Holistik Dr.Kintoko\n\n📖 Materi:\nKelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran\n', 'pilih_aktivitas', 0.996821, '2026-05-20 20:49:24', NULL),
(9, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1. \n2. \n3. \n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 20:51:38', NULL),
(10, 'saya ingin lihat aktivitas', 'Berikut informasinya:\n📋 Daftar Aktivitas:\n\n1. \n2. \n3. \n', 'lihat_aktivitas', 0.999506, '2026-05-20 20:51:49', NULL),
(11, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1. \n2. \n3. \n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 20:56:21', NULL),
(12, '1', '\n📌 \n\n📅 Tanggal:\n2025-07-27 00:00:00\n\n📚 Mata Kuliah:\nKonsultasi Kesehatan Holistik Dr.Kintoko\n\n📖 Materi:\nKelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran\n', 'pilih_aktivitas', 0.996821, '2026-05-20 20:56:25', NULL),
(13, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1. Akses Guest\n2. Akses Manual\n3. Akses Self Enrollment\n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 21:03:04', NULL),
(14, '1', '\n📌 Akses Guest\n\n📅 Tanggal:\n2025-07-27 00:00:00\n\n📚 Mata Kuliah:\nKonsultasi Kesehatan Holistik Dr.Kintoko\n\n📖 Materi:\nKelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran\n', 'pilih_aktivitas', 0.996821, '2026-05-20 21:03:36', NULL),
(15, 'saya ingin kursus', 'Maaf, saya belum memahami pertanyaan itu 😊', 'tanya_silabus', 0.98294, '2026-05-20 21:07:38', NULL),
(16, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1.  pendaftaran untuk kursus melalui Tamu.\n2. pendaftaran untuk akses kursus Manual.\n3.  pendaftaran untuk akses kursus melalui Self\n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 21:08:07', NULL),
(17, '2', '\n📌 pendaftaran untuk akses kursus Manual.\n\n📅 Tanggal:\n2025-07-27 00:00:00\n\n📚 Mata Kuliah:\nKonsultasi Kesehatan Holistik Dr.Kintoko\n\n📖 Materi:\nKelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran\n', 'pilih_aktivitas', 0.996821, '2026-05-20 21:08:13', NULL),
(18, 'kesehatan', '💬 Konsultasi kesehatan tersedia:\n\n1.  pendaftaran untuk kursus melalui Tamu.\n2. pendaftaran untuk akses kursus Manual.\n3.  pendaftaran untuk akses kursus melalui Self\n\nSilakan pilih nomor aktivitas.', 'pilih_topik', 0.99887, '2026-05-20 21:09:28', NULL),
(19, '1', '\n📌  pendaftaran untuk kursus melalui Tamu.\n\n📅 Tanggal:\n2025-07-27 00:00:00\n\n📚 Mata Kuliah:\nKonsultasi Kesehatan Holistik Dr.Kintoko\n\n📖 Materi:\nKelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran\n', 'pilih_aktivitas', 0.996821, '2026-05-20 21:09:33', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `glosarium`
--

CREATE TABLE `glosarium` (
  `id` int NOT NULL,
  `istilah` varchar(255) DEFAULT NULL,
  `deskripsi` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `glosarium`
--

INSERT INTO `glosarium` (`id`, `istilah`, `deskripsi`) VALUES
(1, 'Forum', 'Forum dipakai untuk diskusi asinkron antara dosen dan mahasiswa. Pengguna dapat membuka topik baru, membalas diskusi yang sudah ada, melampirkan file jika diizinkan, dan mengikuti notifikasi agar pembaruan forum tidak terlewat.'),
(2, 'quiz', 'Quiz adalah evaluasi pembelajaran online'),
(3, 'assignment', 'Assignment digunakan untuk mengumpulkan tugas'),
(4, 'chat', 'Chat adalah komunikasi real-time'),
(5, 'wiki', 'Wiki adalah kolaborasi konten');

-- --------------------------------------------------------

--
-- Table structure for table `konsultasi`
--

CREATE TABLE `konsultasi` (
  `id` int NOT NULL,
  `nama_konsultasi` varchar(100) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `konsultasi`
--

INSERT INTO `konsultasi` (`id`, `nama_konsultasi`, `created_at`, `updated_at`) VALUES
(1, 'Konsultasi Kesehatan', '2026-05-20 20:08:47', '2026-05-20 20:08:47'),
(2, 'Konsultasi Karir', '2026-05-04 14:56:40', '2026-05-04 14:56:40');

-- --------------------------------------------------------

--
-- Table structure for table `panduan`
--

CREATE TABLE `panduan` (
  `id` int NOT NULL,
  `pertanyaan` varchar(255) DEFAULT NULL,
  `jawaban` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `panduan`
--

INSERT INTO `panduan` (`id`, `pertanyaan`, `jawaban`) VALUES
(1, 'Unggah file tugas terlalu besar', 'Ukuran file tugas melebihi batas maksimal. Silakan kompres file atau gunakan format yang lebih kecil sebelum mengunggah kembali.'),
(2, 'Gagal login ke e-learning', 'Gagal login biasanya disebabkan oleh username atau password yang salah. Pastikan data yang dimasukkan benar dan koneksi internet stabil.'),
(3, 'Cara enroll mata kuliah', 'Untuk enroll mata kuliah, masuk ke halaman kursus lalu klik tombol enroll atau daftar pada mata kuliah yang diinginkan.'),
(4, 'cara login', 'Masukkan username dan password pada halaman login, lalu klik tombol masuk.'),
(5, 'cara upload tugas', 'Klik menu tugas, lalu pilih upload file dan kirim.'),
(6, 'cara akses rekaman kuliah', 'Masuk ke menu materi, lalu pilih rekaman kuliah.');

-- --------------------------------------------------------

--
-- Table structure for table `pertanyaan_tidak_dikenali`
--

CREATE TABLE `pertanyaan_tidak_dikenali` (
  `id` int NOT NULL,
  `pertanyaan` text NOT NULL,
  `jumlah` int DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `pertanyaan_tidak_dikenali`
--

INSERT INTO `pertanyaan_tidak_dikenali` (`id`, `pertanyaan`, `jumlah`, `created_at`, `updated_at`) VALUES
(2, 'kenapa say askit', 1, '2026-05-18 18:54:15', '2026-05-18 18:54:15'),
(3, 'bagaimana cara login yang benar', 1, '2026-05-18 18:55:53', '2026-05-18 18:55:53'),
(4, 'kejiwaan', 1, '2026-05-20 20:32:02', '2026-05-20 20:32:02'),
(5, 'saya ingin kursus', 1, '2026-05-20 21:07:38', '2026-05-20 21:07:38');

-- --------------------------------------------------------

--
-- Table structure for table `silabus`
--

CREATE TABLE `silabus` (
  `id` int NOT NULL,
  `nama_mk` varchar(255) DEFAULT NULL,
  `materi` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `silabus`
--

INSERT INTO `silabus` (`id`, `nama_mk`, `materi`) VALUES
(1, 'Konsultasi Kesehatan Holistik Dr.Kintoko', 'Kelas Herbal Online by Doktor Kin ini berbasis video. Ada 2 jenis kelas yang ada di IBIK Education 📗 Masuk ke Kelas Gratis 💎 Masuk ke Kelas Premium Khusus pengguna berbayar, dapat link setelah pembayaran'),
(2, 'Konsultasi Kesehatan Holistik Dr.Kintoko', 'Berisi tentang artikel dari berbagai sumber tentang edukasi tanaman herbal'),
(3, 'Konsultasi Kesehatan Holistik Dr.Kintoko', 'Kumpulan artikel 50 tanaman herbal tanaman cabe jawavxvxxxvx');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin_users`
--
ALTER TABLE `admin_users`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `aktivitas`
--
ALTER TABLE `aktivitas`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_konsultasi` (`konsultasi_id`),
  ADD KEY `fk_silabus` (`silabus_id`);

--
-- Indexes for table `chat_logs`
--
ALTER TABLE `chat_logs`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `glosarium`
--
ALTER TABLE `glosarium`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `konsultasi`
--
ALTER TABLE `konsultasi`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `panduan`
--
ALTER TABLE `panduan`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `pertanyaan_tidak_dikenali`
--
ALTER TABLE `pertanyaan_tidak_dikenali`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `silabus`
--
ALTER TABLE `silabus`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin_users`
--
ALTER TABLE `admin_users`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `aktivitas`
--
ALTER TABLE `aktivitas`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `chat_logs`
--
ALTER TABLE `chat_logs`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT for table `glosarium`
--
ALTER TABLE `glosarium`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `konsultasi`
--
ALTER TABLE `konsultasi`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `panduan`
--
ALTER TABLE `panduan`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `pertanyaan_tidak_dikenali`
--
ALTER TABLE `pertanyaan_tidak_dikenali`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `silabus`
--
ALTER TABLE `silabus`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `aktivitas`
--
ALTER TABLE `aktivitas`
  ADD CONSTRAINT `fk_konsultasi` FOREIGN KEY (`konsultasi_id`) REFERENCES `konsultasi` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_silabus` FOREIGN KEY (`silabus_id`) REFERENCES `silabus` (`id`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
