-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3307
-- Generation Time: Apr 08, 2026 at 02:29 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `sertifikasi_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `angka_table`
--

CREATE TABLE `angka_table` (
  `id` int(11) NOT NULL,
  `angka` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `angka_table`
--

INSERT INTO `angka_table` (`id`, `angka`) VALUES
(4, '5'),
(5, '7'),
(6, '1'),
(7, '3'),
(10, '9');

-- --------------------------------------------------------

--
-- Table structure for table `riwayat_bangun_datar`
--

CREATE TABLE `riwayat_bangun_datar` (
  `id` int(11) NOT NULL,
  `bangun_datar` varchar(100) NOT NULL,
  `dimensi` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`dimensi`)),
  `luas` decimal(10,2) NOT NULL,
  `keliling` decimal(10,2) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `riwayat_bangun_datar`
--

INSERT INTO `riwayat_bangun_datar` (`id`, `bangun_datar`, `dimensi`, `luas`, `keliling`, `created_at`) VALUES
(1, 'Persegi', '{\"sisi\": 5.0}', 25.00, 20.00, '2026-04-07 16:08:58'),
(2, 'Persegi', '{\"sisi\": 5.0}', 25.00, 20.00, '2026-04-08 06:19:34'),
(3, 'Persegi', '{\"sisi\": 14.0}', 196.00, 56.00, '2026-04-08 07:36:29'),
(4, 'Persegi Panjang', '{\"panjang\": 13.0, \"lebar\": 7.0}', 91.00, 40.00, '2026-04-08 07:37:02'),
(5, 'Segitiga Sama Sisi', '{\"sisi\": 8.0}', 27.71, 24.00, '2026-04-08 07:37:38'),
(6, 'Persegi', '{\"sisi\": 45.0}', 2025.00, 180.00, '2026-04-08 11:24:45'),
(7, 'Persegi Panjang', '{\"panjang\": 13.0, \"lebar\": 7.0}', 91.00, 40.00, '2026-04-08 11:35:42'),
(8, 'Segitiga Sama Sisi', '{\"sisi\": 8.0}', 27.71, 24.00, '2026-04-08 11:41:11');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `angka_table`
--
ALTER TABLE `angka_table`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `riwayat_bangun_datar`
--
ALTER TABLE `riwayat_bangun_datar`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `angka_table`
--
ALTER TABLE `angka_table`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `riwayat_bangun_datar`
--
ALTER TABLE `riwayat_bangun_datar`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
