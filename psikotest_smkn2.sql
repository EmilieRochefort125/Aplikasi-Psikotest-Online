-- phpMyAdmin SQL Dump
-- version 6.0.0-dev+20260404.342135b31b
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: May 09, 2026 at 01:38 AM
-- Server version: 8.4.3
-- PHP Version: 8.3.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `psikotest_smkn2`
--

-- --------------------------------------------------------

--
-- Table structure for table `hasil`
--

CREATE TABLE `hasil` (
  `id_hasil` int NOT NULL,
  `id_user` varchar(10) DEFAULT NULL,
  `id_kategori` varchar(10) DEFAULT NULL,
  `total_skor` int DEFAULT NULL,
  `hasil_kategori` varchar(100) DEFAULT NULL,
  `deskripsi` text,
  `tanggal` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `test_id` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `hasil`
--

INSERT INTO `hasil` (`id_hasil`, `id_user`, `id_kategori`, `total_skor`, `hasil_kategori`, `deskripsi`, `tanggal`, `test_id`) VALUES
(66, '1e4fb627', 'K001', 460, 'linguistik & logika_matematika', 'Kecerdasan seimbang di: Linguistik, Logika Matematika', '2026-05-05 14:15:46', '3a1e1933-a4fb-4cc3-8560-c61757d46141'),
(67, '1e4fb627', 'K002', NULL, 'ISTJ', 'Kepribadian MBTI', '2026-05-05 15:13:19', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(68, '1e4fb627', 'K003', NULL, 'Visual', 'Gunakan diagram, warna, dan peta konsep saat belajar.', '2026-05-05 15:14:29', 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(69, '1e4fb627', 'K004', 80, 'Baik (Stabil)', 'Kondisi emosi Anda cenderung stabil. Tetap jaga keseimbangan antara waktu belajar dan istirahat agar tidak kelelahan.', '2026-05-05 15:19:31', '65236a41-cf88-441b-92d7-4b4fea91458d'),
(70, '56418188', 'K001', NULL, 'linguistik', NULL, '2026-05-06 04:24:48', '9124588a-1837-4f30-bd44-db49a43509a7'),
(71, '56418188', 'K002', NULL, 'ISTJ', NULL, '2026-05-06 04:27:24', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(72, '56418188', 'K003', NULL, 'Kinesthetic', NULL, '2026-05-06 04:30:42', '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(73, '56418188', 'K004', NULL, 'Cukup (Perlu Relaksasi)', NULL, '2026-05-06 04:34:09', '86f62aa1-7690-4617-bb81-a6eb96a48137');

-- --------------------------------------------------------

--
-- Table structure for table `jawaban_user`
--

CREATE TABLE `jawaban_user` (
  `id` int NOT NULL,
  `id_user` varchar(10) DEFAULT NULL,
  `id_soal` varchar(10) DEFAULT NULL,
  `skala` int DEFAULT NULL,
  `jawaban` varchar(5) DEFAULT NULL,
  `test_id` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `jawaban_user`
--

INSERT INTO `jawaban_user` (`id`, `id_user`, `id_soal`, `skala`, `jawaban`, `test_id`) VALUES
(8153, '1e4fb627', 'S201', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8154, '1e4fb627', 'S202', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8155, '1e4fb627', 'S203', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8156, '1e4fb627', 'S204', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8157, '1e4fb627', 'S205', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8158, '1e4fb627', 'S206', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8159, '1e4fb627', 'S207', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8160, '1e4fb627', 'S208', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8161, '1e4fb627', 'S209', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8162, '1e4fb627', 'S210', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8163, '1e4fb627', 'S211', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8164, '1e4fb627', 'S212', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8165, '1e4fb627', 'S213', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8166, '1e4fb627', 'S214', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8167, '1e4fb627', 'S215', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8168, '1e4fb627', 'S216', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8169, '1e4fb627', 'S217', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8170, '1e4fb627', 'S218', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8171, '1e4fb627', 'S219', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8172, '1e4fb627', 'S220', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8173, '1e4fb627', 'S221', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8174, '1e4fb627', 'S222', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8175, '1e4fb627', 'S223', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8176, '1e4fb627', 'S224', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8177, '1e4fb627', 'S225', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8178, '1e4fb627', 'S226', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8179, '1e4fb627', 'S227', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8180, '1e4fb627', 'S228', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8181, '1e4fb627', 'S229', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8182, '1e4fb627', 'S230', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8183, '1e4fb627', 'S231', NULL, 'A', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8184, '1e4fb627', 'S232', NULL, 'B', '086d6111-f88a-4ea9-a4d4-71858c6fb81d'),
(8185, '1e4fb627', 'G301', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8186, '1e4fb627', 'G302', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8187, '1e4fb627', 'G303', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8188, '1e4fb627', 'G304', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8189, '1e4fb627', 'G305', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8190, '1e4fb627', 'G306', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8191, '1e4fb627', 'G307', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8192, '1e4fb627', 'G308', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8193, '1e4fb627', 'G309', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8194, '1e4fb627', 'G310', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8195, '1e4fb627', 'G311', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8196, '1e4fb627', 'G312', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8197, '1e4fb627', 'G313', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8198, '1e4fb627', 'G314', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8199, '1e4fb627', 'G315', 5, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8200, '1e4fb627', 'G316', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8201, '1e4fb627', 'G317', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8202, '1e4fb627', 'G318', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8203, '1e4fb627', 'G319', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8204, '1e4fb627', 'G320', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8205, '1e4fb627', 'G321', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8206, '1e4fb627', 'G322', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8207, '1e4fb627', 'G323', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8208, '1e4fb627', 'G324', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8209, '1e4fb627', 'G327', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8210, '1e4fb627', 'G328', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8211, '1e4fb627', 'G329', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8212, '1e4fb627', 'G401', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8213, '1e4fb627', 'G404', 1, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8214, '1e4fb627', 'G405', 3, NULL, 'f09d1064-f3ce-4d35-93e6-f9e37a57e965'),
(8215, '1e4fb627', 'E401', 4, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8216, '1e4fb627', 'E402', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8217, '1e4fb627', 'E403', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8218, '1e4fb627', 'E404', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8219, '1e4fb627', 'E405', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8220, '1e4fb627', 'E406', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8221, '1e4fb627', 'E407', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8222, '1e4fb627', 'E408', 4, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8223, '1e4fb627', 'E409', 4, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8224, '1e4fb627', 'E410', 4, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8225, '1e4fb627', 'E411', 4, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8226, '1e4fb627', 'E412', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8227, '1e4fb627', 'E413', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8228, '1e4fb627', 'E414', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8229, '1e4fb627', 'E415', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8230, '1e4fb627', 'E416', 1, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8231, '1e4fb627', 'E417', 1, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8232, '1e4fb627', 'E418', 1, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8233, '1e4fb627', 'E419', 1, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8234, '1e4fb627', 'E420', 1, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8235, '1e4fb627', 'E421', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8236, '1e4fb627', 'E422', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8237, '1e4fb627', 'E423', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8238, '1e4fb627', 'E424', 3, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8239, '1e4fb627', 'E425', 5, NULL, '65236a41-cf88-441b-92d7-4b4fea91458d'),
(8368, '56418188', 'S001', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8369, '56418188', 'S002', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8370, '56418188', 'S003', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8371, '56418188', 'S004', 2, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8372, '56418188', 'S005', 2, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8373, '56418188', 'S006', 2, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8374, '56418188', 'S007', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8375, '56418188', 'S008', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8376, '56418188', 'S009', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8377, '56418188', 'S010', 1, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8378, '56418188', 'S011', 4, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8379, '56418188', 'S012', 4, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8380, '56418188', 'S013', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8381, '56418188', 'S014', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8382, '56418188', 'S015', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8383, '56418188', 'S016', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8384, '56418188', 'S017', 3, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8385, '56418188', 'S018', 4, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8386, '56418188', 'S019', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8387, '56418188', 'S020', 5, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8388, '56418188', 'S021', 1, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8389, '56418188', 'S022', 1, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8390, '56418188', 'S023', 1, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8391, '56418188', 'S024', 1, NULL, '9124588a-1837-4f30-bd44-db49a43509a7'),
(8392, '56418188', 'S201', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8393, '56418188', 'S202', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8394, '56418188', 'S203', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8395, '56418188', 'S204', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8396, '56418188', 'S205', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8397, '56418188', 'S206', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8398, '56418188', 'S207', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8399, '56418188', 'S208', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8400, '56418188', 'S209', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8401, '56418188', 'S210', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8402, '56418188', 'S211', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8403, '56418188', 'S212', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8404, '56418188', 'S213', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8405, '56418188', 'S214', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8406, '56418188', 'S215', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8407, '56418188', 'S216', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8408, '56418188', 'S217', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8409, '56418188', 'S218', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8410, '56418188', 'S219', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8411, '56418188', 'S220', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8412, '56418188', 'S221', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8413, '56418188', 'S222', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8414, '56418188', 'S223', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8415, '56418188', 'S224', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8416, '56418188', 'S225', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8417, '56418188', 'S226', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8418, '56418188', 'S227', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8419, '56418188', 'S228', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8420, '56418188', 'S229', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8421, '56418188', 'S230', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8422, '56418188', 'S231', NULL, 'B', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8423, '56418188', 'S232', NULL, 'A', '0fedf97a-229c-4e15-b3ca-7e6b24793edf'),
(8424, '56418188', 'G301', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8425, '56418188', 'G302', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8426, '56418188', 'G303', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8427, '56418188', 'G304', 2, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8428, '56418188', 'G305', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8429, '56418188', 'G306', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8430, '56418188', 'G307', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8431, '56418188', 'G308', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8432, '56418188', 'G309', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8433, '56418188', 'G310', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8434, '56418188', 'G311', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8435, '56418188', 'G312', 2, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8436, '56418188', 'G313', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8437, '56418188', 'G314', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8438, '56418188', 'G315', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8439, '56418188', 'G316', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8440, '56418188', 'G317', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8441, '56418188', 'G318', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8442, '56418188', 'G319', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8443, '56418188', 'G320', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8444, '56418188', 'G321', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8445, '56418188', 'G322', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8446, '56418188', 'G323', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8447, '56418188', 'G324', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8448, '56418188', 'G327', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8449, '56418188', 'G328', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8450, '56418188', 'G329', 5, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8451, '56418188', 'G401', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8452, '56418188', 'G404', 3, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8453, '56418188', 'G405', 4, NULL, '9fb1326f-542c-4583-a5a6-6da0cb534450'),
(8454, '56418188', 'E401', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8455, '56418188', 'E402', 5, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8456, '56418188', 'E403', 2, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8457, '56418188', 'E404', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8458, '56418188', 'E405', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8459, '56418188', 'E406', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8460, '56418188', 'E407', 2, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8461, '56418188', 'E408', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8462, '56418188', 'E409', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8463, '56418188', 'E410', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8464, '56418188', 'E411', 2, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8465, '56418188', 'E412', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8466, '56418188', 'E413', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8467, '56418188', 'E414', 5, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8468, '56418188', 'E415', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8469, '56418188', 'E416', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8470, '56418188', 'E417', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8471, '56418188', 'E418', 5, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8472, '56418188', 'E419', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8473, '56418188', 'E420', 5, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8474, '56418188', 'E421', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8475, '56418188', 'E422', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8476, '56418188', 'E423', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8477, '56418188', 'E424', 3, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137'),
(8478, '56418188', 'E425', 4, NULL, '86f62aa1-7690-4617-bb81-a6eb96a48137');

-- --------------------------------------------------------

--
-- Table structure for table `kategori`
--

CREATE TABLE `kategori` (
  `id_kategori` varchar(10) NOT NULL,
  `nama_kategori` varchar(100) DEFAULT NULL,
  `deskripsi` text,
  `tipe` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `kategori`
--

INSERT INTO `kategori` (`id_kategori`, `nama_kategori`, `deskripsi`, `tipe`) VALUES
('K001', 'Kecerdasan Majemuk', 'Tes berdasarkan teori Multiple Intelligence dari Howard Gardner', 'skala'),
('K002', 'Tes Kepribadian MBTI', 'Tes ini mengidentifikasi bagaimana cara terbaik bagi seorang murid untuk menyerap informasi. Apakah melalui Visual (melihat gambar/grafik), Auditori (mendengar penjelasan), atau Kinestetik (praktik langsung). Ini sangat berguna agar murid bisa belajar lebih efektif.', 'pilihan'),
('K003', 'Tes Gaya Belajar', 'Tes untuk mengetahui gaya belajar (Visual, Auditory, Kinesthetic)', 'skala'),
('K004', 'Kesejahteraan Emosi', 'Tes untuk mengetahui kondisi emosi dan tingkat stres ringan.', 'skala');

-- --------------------------------------------------------

--
-- Table structure for table `log_aktivitas`
--

CREATE TABLE `log_aktivitas` (
  `id` int NOT NULL,
  `nama_user` varchar(100) DEFAULT NULL,
  `role_user` varchar(50) DEFAULT NULL,
  `aksi` varchar(50) DEFAULT NULL,
  `detail` text,
  `tanggal_waktu` datetime DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `log_aktivitas`
--

INSERT INTO `log_aktivitas` (`id`, `nama_user`, `role_user`, `aksi`, `detail`, `tanggal_waktu`) VALUES
(60, 'Valencia Julie Fasila', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes Kecerdasan Majemuk dengan hasil dominan: linguistik', '2026-04-27 16:57:34'),
(61, 'Valencia Julie Fasila', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Visual', '2026-04-27 17:01:02'),
(62, 'Valencia Julie Fasila', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ISFJ', '2026-04-27 17:02:39'),
(63, 'Valencia Julie Fasila', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Butuh Perhatian (Stres Tinggi)', '2026-04-27 17:06:25'),
(64, 'Mitchka Hipa Kayla', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes Kecerdasan Majemuk dengan hasil dominan: linguistik', '2026-04-27 17:14:16'),
(65, 'Mitchka Hipa Kayla', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Visual', '2026-04-27 17:20:12'),
(66, 'Mitchka Hipa Kayla', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ENFJ', '2026-04-27 17:24:43'),
(67, 'Mitchka Hipa Kayla', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Cukup (Perlu Relaksasi)', '2026-04-27 17:26:53'),
(68, 'Artoria Pendragon', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: linguistik', '2026-04-27 17:37:44'),
(69, 'Artoria Pendragon', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Auditory', '2026-04-27 17:43:21'),
(70, 'Artoria Pendragon', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ENFP', '2026-04-27 17:45:06'),
(71, 'Artoria Pendragon', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Baik (Stabil)', '2026-04-27 17:48:00'),
(72, 'Charlotte', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: interpersonal', '2026-04-27 17:51:27'),
(73, 'Charlotte', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Auditory', '2026-04-27 17:54:43'),
(74, 'Charlotte', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ENTP', '2026-04-27 18:26:49'),
(75, 'Charlotte', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Cukup (Perlu Relaksasi)', '2026-04-27 18:28:50'),
(76, 'Lutfi Halimawan', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: naturalis', '2026-04-27 18:38:50'),
(77, 'Lutfi Halimawan', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Visual & Kinesthetic', '2026-04-27 20:09:20'),
(78, 'Lutfi Halimawan', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ESTP', '2026-04-27 20:11:50'),
(79, 'Lutfi Halimawan', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Baik (Stabil)', '2026-04-27 20:15:42'),
(80, 'Maliq Darma Hidayah', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: logika_matematika & intrapersonal', '2026-04-27 20:21:23'),
(81, 'Maliq Darma Hidayah', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Auditory', '2026-04-28 06:57:24'),
(82, 'Maliq Darma Hidayah', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ESFJ', '2026-04-28 07:09:58'),
(83, 'Maliq Darma Hidayah', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Cukup (Perlu Relaksasi)', '2026-04-28 07:11:19'),
(84, 'Sai Akuto', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: musikal & interpersonal', '2026-04-28 07:22:14'),
(85, 'Sai Akuto', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Auditory', '2026-04-28 10:23:30'),
(87, 'Featherine Augustus Aurora', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: linguistik & logika_matematika', '2026-04-28 12:39:37'),
(88, 'Rasyad Sakhiy Zahran', 'siswa', 'SELESAI TES K001', 'Hasil: Linguistik & Musikal (Hibrida) (Test ID: 4096aba3-0f3d-4551-9eee-0bc0bf338916)', '2026-04-28 22:07:29'),
(89, 'Rasyad Sakhiy Zahran', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ISTP', '2026-04-29 08:30:04'),
(90, 'Muhammad Zidane Rudiansyah ', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: intrapersonal', '2026-04-30 20:50:59'),
(91, 'Muhammad Zidane Rudiansyah ', 'siswa', 'SELESAI TES K002', 'Menyelesaikan tes Kepribadian MBTI dengan hasil: ESFJ', '2026-04-30 20:52:08'),
(92, 'Muhammad Zidane Rudiansyah ', 'siswa', 'SELESAI TES K003', 'Menyelesaikan tes Gaya Belajar dengan hasil: Kinesthetic', '2026-04-30 20:53:13'),
(93, 'Muhammad Zidane Rudiansyah ', 'siswa', 'SELESAI TES K004', 'Menyelesaikan tes Kesejahteraan Emosi dengan status: Baik (Stabil)', '2026-04-30 20:54:44'),
(94, 'Muhammad Zidane Rudiansyah', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: linguistik', '2026-05-04 10:04:43'),
(95, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Muhammad Zidane Rudiansyah', '2026-05-05 13:02:09'),
(96, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa ID: d9230b30', '2026-05-05 13:03:44'),
(97, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa ID: d9230b30', '2026-05-05 13:04:00'),
(98, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa ID: d9230b30', '2026-05-05 13:05:30'),
(99, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Maliq Darma Hidayah (NIS Baru: 10244019)', '2026-05-05 13:10:15'),
(100, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Maliq Darma Hidayah (NIS: 10244011, Gender: P)', '2026-05-05 13:33:46'),
(101, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Maliq Darma Hidayah (NIS: 10244011, Gender: L)', '2026-05-05 13:34:01'),
(102, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Maliq Darma Hidayah (NIS: 10244011, Gender: P)', '2026-05-05 13:34:08'),
(103, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Maliq Darma Hidayah (NIS: 10244011, Gender: L)', '2026-05-05 13:34:14'),
(104, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Maliq Darma Hidayah', '2026-05-05 20:40:52'),
(105, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Muhammad Zidane Rudiansyah ', '2026-05-05 20:40:57'),
(106, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Valencia Julie Fasila', '2026-05-05 20:40:59'),
(107, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Lutfi Halimawan', '2026-05-05 20:41:02'),
(108, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Savero Bintang Banu Zahran', '2026-05-05 20:41:04'),
(109, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Naisha Ashifa Aurelya', '2026-05-05 20:41:07'),
(110, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Featherine Augustus Aurora', '2026-05-05 20:41:23'),
(111, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Artoria Pendragon', '2026-05-05 20:41:26'),
(112, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Rasyad Sakhiy Zahran', '2026-05-05 20:41:28'),
(113, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Mitchka Hipa Kayla', '2026-05-05 20:41:30'),
(114, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Charlotte', '2026-05-05 20:41:32'),
(115, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Sai Akuto', '2026-05-05 20:41:34'),
(116, 'Admin SMKN 2', 'admin', 'KOSONGKAN MASTER DATA', 'Menghapus SEMUA data siswa beserta hasil tesnya secara massal.', '2026-05-05 20:44:02'),
(117, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Muhammad Zidane Rudiansyah  (NIS: 10243210)', '2026-05-05 20:52:14'),
(118, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Rasyad Sakhiy Zahran (NIS: 10243211)', '2026-05-05 20:52:30'),
(119, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Valencia Julie Fasila (NIS: 10243212)', '2026-05-05 20:52:46'),
(120, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Mitchka Hipa Kayla (NIS: 10243213)', '2026-05-05 20:53:04'),
(121, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Lutfi Halimawan (NIS: 10243214)', '2026-05-05 20:53:25'),
(122, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Maliq Darma Hidayah (NIS: 10243215)', '2026-05-05 20:53:43'),
(123, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Naisha Asyifa Aurelia (NIS: 10243216)', '2026-05-05 20:55:04'),
(124, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Featherine Augustus Aurora (NIS: 10243217)', '2026-05-05 20:55:20'),
(125, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Sai Akuto (NIS: 10243218)', '2026-05-05 20:55:40'),
(126, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Raditya Savero (NIS: 10243219)', '2026-05-05 20:55:59'),
(127, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Savero Bintang Banu Zahran (NIS: 10243220)', '2026-05-05 20:56:51'),
(128, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Nauval Jaya Kusuma (NIS: 10243221)', '2026-05-05 20:57:16'),
(129, 'Muhammad Zidane Rudiansyah ', 'siswa', 'SELESAI TES K001', 'Menyelesaikan tes K001 dengan hasil: linguistik & logika_matematika', '2026-05-05 21:15:46'),
(130, 'Admin SMKN 2', 'admin', 'EDIT SISWA', 'Mengubah data siswa: Featherine Augustus Aurora (NIS: 10243217, Gender: L)', '2026-05-07 08:49:59'),
(131, 'Admin SMKN 2', 'admin', 'TAMBAH SISWA', 'Menambahkan siswa baru: Renri Ibrahim Ramdan Pratama (NIS: 10243276)', '2026-05-07 09:16:48'),
(132, 'Admin SMKN 2', 'admin', 'BUAT ADMIN BARU', 'Menambahkan admin baru: renri (NIS: 123)', '2026-05-07 09:23:05'),
(133, 'Admin SMKN 2', 'admin', 'HAPUS SISWA', 'Menghapus total data siswa: Renri Ibrahim Ramdan Pratama', '2026-05-07 16:43:46');

-- --------------------------------------------------------

--
-- Table structure for table `mapping_gaya_belajar`
--

CREATE TABLE `mapping_gaya_belajar` (
  `id_soal` varchar(10) DEFAULT NULL,
  `visual` int DEFAULT NULL,
  `auditory` int DEFAULT NULL,
  `kinesthetic` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `mapping_gaya_belajar`
--

INSERT INTO `mapping_gaya_belajar` (`id_soal`, `visual`, `auditory`, `kinesthetic`) VALUES
('S101', 1, 0, 0),
('S104', 1, 0, 0),
('S107', 1, 0, 0),
('S110', 1, 0, 0),
('S113', 1, 0, 0),
('S116', 1, 0, 0),
('S119', 1, 0, 0),
('S122', 1, 0, 0),
('S125', 1, 0, 0),
('S128', 1, 0, 0),
('S102', 0, 1, 0),
('S105', 0, 1, 0),
('S108', 0, 1, 0),
('S111', 0, 1, 0),
('S114', 0, 1, 0),
('S117', 0, 1, 0),
('S120', 0, 1, 0),
('S123', 0, 1, 0),
('S126', 0, 1, 0),
('S129', 0, 1, 0),
('S103', 0, 0, 1),
('S106', 0, 0, 1),
('S109', 0, 0, 1),
('S112', 0, 0, 1),
('S115', 0, 0, 1),
('S118', 0, 0, 1),
('S121', 0, 0, 1),
('S124', 0, 0, 1),
('S127', 0, 0, 1),
('S130', 0, 0, 1);

-- --------------------------------------------------------

--
-- Table structure for table `soal`
--

CREATE TABLE `soal` (
  `id_soal` varchar(10) NOT NULL,
  `id_kategori` varchar(10) DEFAULT NULL,
  `pertanyaan` text,
  `opsi_a` text,
  `opsi_b` text,
  `opsi_c` text,
  `opsi_d` text,
  `jawaban_benar` char(1) DEFAULT NULL,
  `tipe_soal` varchar(20) DEFAULT NULL,
  `sub_kategori` varchar(50) DEFAULT NULL,
  `dimensi` varchar(1) DEFAULT NULL,
  `gaya` varchar(20) DEFAULT NULL,
  `tipe` varchar(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `soal`
--

INSERT INTO `soal` (`id_soal`, `id_kategori`, `pertanyaan`, `opsi_a`, `opsi_b`, `opsi_c`, `opsi_d`, `jawaban_benar`, `tipe_soal`, `sub_kategori`, `dimensi`, `gaya`, `tipe`) VALUES
('E401', 'K004', 'Saya merasa lelah secara mental akhir-akhir ini', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E402', 'K004', 'Saya sulit berhenti memikirkan kesalahan yang sudah lewat (overthinking)', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E403', 'K004', 'Saya merasa tenang dan damai dalam menjalani hari-hari di sekolah', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E404', 'K004', 'Tugas sekolah dan laporan praktik terasa sangat membebani pikiran saya', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E405', 'K004', 'Saya mendapatkan waktu istirahat dan tidur yang cukup setiap malam', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E406', 'K004', 'Saya merasa cemas secara tiba-tiba tanpa alasan yang jelas', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E407', 'K004', 'Saya mampu mengendalikan amarah atau emosi saat ada masalah', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E408', 'K004', 'Saya merasa tidak nyaman berada di lingkungan sekolah atau kelas', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E409', 'K004', 'Saya menikmati hobi atau aktivitas di luar jam sekolah', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E410', 'K004', 'Sulit bagi saya untuk merasa rileks meskipun sedang waktu luang', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E411', 'K004', 'Saya merasa bersemangat berangkat ke sekolah di pagi hari', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E412', 'K004', 'Saya merasa putus asa saat menghadapi materi pelajaran yang sulit', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E413', 'K004', 'Saya memiliki teman atau orang yang bisa saya ajak bicara saat stres', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E414', 'K004', 'Saya merasa sangat khawatir tentang masa depan saya setelah lulus SMK', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E415', 'K004', 'Saya merasa hidup saya berjalan dengan seimbang antara belajar dan bermain', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E416', 'K004', 'Saya sering merasa pusing atau sakit perut karena terlalu banyak pikiran', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E417', 'K004', 'Saya merasa bangga dengan kemampuan yang saya miliki saat ini', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E418', 'K004', 'Saya merasa orang lain (guru/orang tua) menuntut terlalu banyak dari saya', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E419', 'K004', 'Saya merasa percaya diri bisa menghadapi tantangan di masa depan', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E420', 'K004', 'Saya merasa sendirian meskipun berada di tengah keramaian', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E421', 'K004', 'Saya bisa berkonsentrasi dengan baik saat mengerjakan tugas', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E422', 'K004', 'Hal-hal kecil seringkali membuat saya merasa sangat sedih atau kesal', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E423', 'K004', 'Saya merasa masa depan saya terlihat cerah dan penuh harapan', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('E424', 'K004', 'Saya merasa takut jika tidak bisa mendapatkan pekerjaan setelah lulus', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'negatif'),
('E425', 'K004', 'Saya memaafkan diri sendiri ketika melakukan kesalahan dalam praktik', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'positif'),
('G301', 'K003', 'Saat mempelajari hal baru, saya lebih cepat paham jika ada bagan atau diagram yang menjelaskannya.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G302', 'K003', 'Saya cenderung mencari ilustrasi atau grafik untuk memperjelas teks yang terlalu panjang.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G303', 'K003', 'Saya lebih mudah mengingat wajah seseorang daripada mengingat namanya.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G304', 'K003', 'Catatan saya biasanya penuh dengan warna, coretan, atau highlight agar menarik dipandang.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G305', 'K003', 'Saya bisa dengan mudah membayangkan rute perjalanan atau arah jalan di dalam kepala saya.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G306', 'K003', 'Saya lebih memilih menonton tutorial di YouTube daripada hanya mendengarkan instruksi lewat telepon.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G307', 'K003', 'Saya lebih fokus saat membaca buku/artikel sendiri dibandingkan mendengarkan ceramah di kelas.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G308', 'K003', 'Saya sering memperhatikan ekspresi wajah lawan bicara untuk benar-benar memahami maksud mereka.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G309', 'K003', 'Saya sering membuat mind-map atau corat-coret visual untuk menyambungkan ide-ide yang rumit.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G310', 'K003', 'Ketika ujian, saya sering bisa mengingat letak tulisan atau gambar di halaman buku tertentu.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Visual', NULL),
('G311', 'K003', 'Saya merasa lebih cepat mengerti jika materi disampaikan secara langsung melalui ceramah atau presentasi lisan.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G312', 'K003', 'Saya jarang merasa bosan saat harus mendengarkan penjelasan yang panjang dari guru atau narasumber.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G313', 'K003', 'Saya lebih mudah menghafal lirik lagu atau ucapan seseorang daripada mengingat apa yang saya baca.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G314', 'K003', 'Mengungkapkan ide melalui diskusi kelompok membantu saya menjernihkan pikiran yang bingung.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G315', 'K003', 'Saya lebih suka mendengarkan podcast atau rekaman suara untuk memahami sebuah topik baru.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G316', 'K003', 'Saat membaca petunjuk yang sulit, saya biasanya meminta seseorang untuk membacakannya untuk saya.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G317', 'K003', 'Saya sering berbicara pada diri sendiri atau membaca dengan suara keras untuk membantu konsentrasi.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G318', 'K003', 'Cara terbaik saya menguasai materi adalah dengan mencoba menjelaskannya kembali kepada orang lain.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G319', 'K003', 'Suara-suara di sekitar atau diskusi kecil justru terkadang membuat saya lebih fokus belajar.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G320', 'K003', 'Saya merasa instruksi tertulis seringkali membingungkan sebelum saya mendengar instruksi verbalnya.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Auditory', NULL),
('G321', 'K003', 'Saya lebih cepat menguasai keterampilan baru jika saya langsung mencobanya sendiri (trial and error).', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G322', 'K003', 'Saya merasa gelisah atau sulit berkonsentrasi jika harus duduk diam dalam waktu lama saat belajar.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G323', 'K003', 'Saat berbicara atau menjelaskan sesuatu, saya cenderung banyak menggunakan gerakan tangan atau bahasa tubuh.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G324', 'K003', 'Saya sering merasa lebih mudah menghafal sesuatu sambil berjalan mondar-mandir atau melakukan aktivitas fisik ringan.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G327', 'K003', 'Saya lebih mudah memahami konsep yang abstrak jika ada alat peraga atau simulasi yang bisa saya gerakkan.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G328', 'K003', 'Saat belajar matematika atau sains, saya terbantu jika menggunakan benda nyata atau model 3D.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G329', 'K003', 'Saya memerlukan jeda istirahat yang sering untuk sekadar peregangan agar pikiran tetap segar saat belajar.', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G401', 'K003', 'Saya belajar lebih cepat dengan praktik langsung', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G404', 'K003', 'Saya suka mencoba langsung daripada membaca teori', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('G405', 'K003', 'Saya belajar lebih baik melalui pengalaman', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'Kinesthetic', NULL),
('S001', 'K001', 'Saya suka membaca buku atau artikel', NULL, NULL, NULL, NULL, NULL, NULL, 'linguistik', NULL, NULL, NULL),
('S002', 'K001', 'Saya suka menulis cerita, catatan, atau jurnal', NULL, NULL, NULL, NULL, NULL, NULL, 'linguistik', NULL, NULL, NULL),
('S003', 'K001', 'Saya mudah memahami kata-kata atau bahasa', NULL, NULL, NULL, NULL, NULL, NULL, 'linguistik', NULL, NULL, NULL),
('S004', 'K001', 'Saya suka berhitung atau matematika', NULL, NULL, NULL, NULL, NULL, NULL, 'logika_matematika', NULL, NULL, NULL),
('S005', 'K001', 'Saya suka memecahkan masalah logika', NULL, NULL, NULL, NULL, NULL, NULL, 'logika_matematika', NULL, NULL, NULL),
('S006', 'K001', 'Saya sering berpikir secara sistematis', NULL, NULL, NULL, NULL, NULL, NULL, 'logika_matematika', NULL, NULL, NULL),
('S007', 'K001', 'Saya suka menggambar atau mendesain sesuatu', NULL, NULL, NULL, NULL, NULL, NULL, 'visual_spasial', NULL, NULL, NULL),
('S008', 'K001', 'Saya mudah memahami gambar, diagram, atau peta', NULL, NULL, NULL, NULL, NULL, NULL, 'visual_spasial', NULL, NULL, NULL),
('S009', 'K001', 'Saya sering membayangkan sesuatu dalam bentuk visual', NULL, NULL, NULL, NULL, NULL, NULL, 'visual_spasial', NULL, NULL, NULL),
('S010', 'K001', 'Saya suka aktivitas fisik seperti olahraga', NULL, NULL, NULL, NULL, NULL, NULL, 'kinestetik', NULL, NULL, NULL),
('S011', 'K001', 'Saya lebih mudah belajar dengan praktik langsung', NULL, NULL, NULL, NULL, NULL, NULL, 'kinestetik', NULL, NULL, NULL),
('S012', 'K001', 'Saya suka mencoba langsung daripada hanya melihat', NULL, NULL, NULL, NULL, NULL, NULL, 'kinestetik', NULL, NULL, NULL),
('S013', 'K001', 'Saya suka musik atau lagu', NULL, NULL, NULL, NULL, NULL, NULL, 'musikal', NULL, NULL, NULL),
('S014', 'K001', 'Saya peka terhadap nada atau ritme', NULL, NULL, NULL, NULL, NULL, NULL, 'musikal', NULL, NULL, NULL),
('S015', 'K001', 'Saya mudah mengingat sesuatu lewat musik', NULL, NULL, NULL, NULL, NULL, NULL, 'musikal', NULL, NULL, NULL),
('S016', 'K001', 'Saya mudah bergaul dengan orang lain', NULL, NULL, NULL, NULL, NULL, NULL, 'interpersonal', NULL, NULL, NULL),
('S017', 'K001', 'Saya suka bekerja dalam tim', NULL, NULL, NULL, NULL, NULL, NULL, 'interpersonal', NULL, NULL, NULL),
('S018', 'K001', 'Saya memahami perasaan orang lain', NULL, NULL, NULL, NULL, NULL, NULL, 'interpersonal', NULL, NULL, NULL),
('S019', 'K001', 'Saya memahami kelebihan dan kekurangan diri saya', NULL, NULL, NULL, NULL, NULL, NULL, 'intrapersonal', NULL, NULL, NULL),
('S020', 'K001', 'Saya sering merenung atau berpikir tentang diri sendiri', NULL, NULL, NULL, NULL, NULL, NULL, 'intrapersonal', NULL, NULL, NULL),
('S021', 'K001', 'Saya memiliki tujuan hidup yang jelas', NULL, NULL, NULL, NULL, NULL, NULL, 'intrapersonal', NULL, NULL, NULL),
('S022', 'K001', 'Saya suka alam seperti tumbuhan atau hewan', NULL, NULL, NULL, NULL, NULL, NULL, 'naturalis', NULL, NULL, NULL),
('S023', 'K001', 'Saya peduli terhadap lingkungan sekitar', NULL, NULL, NULL, NULL, NULL, NULL, 'naturalis', NULL, NULL, NULL),
('S024', 'K001', 'Saya tertarik mempelajari hal-hal tentang alam', NULL, NULL, NULL, NULL, NULL, NULL, 'naturalis', NULL, NULL, NULL),
('S201', 'K002', 'Saat bertemu orang baru kamu...', 'Memulai pembicaraan', 'Menunggu dia mulai', NULL, NULL, NULL, NULL, 'E', 'E', NULL, NULL),
('S202', 'K002', 'Kamu merasa lebih berenergi saat...', 'Bersama banyak orang', 'Sendirian', NULL, NULL, NULL, NULL, 'E', 'E', NULL, NULL),
('S203', 'K002', 'Dalam kelompok kamu biasanya...', 'Aktif berbicara', 'Lebih banyak mendengar', NULL, NULL, NULL, NULL, 'E', 'E', NULL, NULL),
('S204', 'K002', 'Kamu lebih suka...', 'Banyak teman', 'Sedikit tapi dekat', NULL, NULL, NULL, NULL, 'E', 'E', NULL, NULL),
('S205', 'K002', 'Saat ada masalah kamu...', 'Cerita ke orang', 'Memendam sendiri', NULL, NULL, NULL, NULL, 'I', 'E', NULL, NULL),
('S206', 'K002', 'Kamu lebih nyaman...', 'Sendirian', 'Bersama orang banyak', NULL, NULL, NULL, NULL, 'I', 'I', NULL, NULL),
('S207', 'K002', 'Energi kamu kembali saat...', 'Menyendiri', 'Bersosialisasi', NULL, NULL, NULL, NULL, 'I', 'I', NULL, NULL),
('S208', 'K002', 'Kamu biasanya...', 'Pendiam', 'Ekspresif', NULL, NULL, NULL, NULL, 'I', 'I', NULL, NULL),
('S209', 'K002', 'Kamu butuh waktu untuk...', 'Mengenal orang', 'Langsung akrab', NULL, NULL, NULL, NULL, 'S', 'I', NULL, NULL),
('S210', 'K002', 'Kamu lebih suka...', 'Lingkungan tenang', 'Lingkungan ramai', NULL, NULL, NULL, NULL, 'S', 'I', NULL, NULL),
('S211', 'K002', 'Kamu lebih percaya...', 'Fakta', 'Intuisi', NULL, NULL, NULL, NULL, 'S', 'S', NULL, NULL),
('S212', 'K002', 'Kamu fokus pada...', 'Detail', 'Gambaran besar', NULL, NULL, NULL, NULL, 'S', 'S', NULL, NULL),
('S213', 'K002', 'Kamu lebih suka...', 'Hal nyata', 'Ide abstrak', NULL, NULL, NULL, NULL, 'N', 'S', NULL, NULL),
('S214', 'K002', 'Kamu memilih...', 'Pengalaman langsung', 'Teori', NULL, NULL, NULL, NULL, 'N', 'S', NULL, NULL),
('S215', 'K002', 'Kamu lebih nyaman dengan...', 'Data jelas', 'Kemungkinan', NULL, NULL, NULL, NULL, 'N', 'S', NULL, NULL),
('S216', 'K002', 'Kamu lebih tertarik pada...', 'Ide masa depan', 'Hal saat ini', NULL, NULL, NULL, NULL, 'N', 'N', NULL, NULL),
('S217', 'K002', 'Kamu suka...', 'Berimajinasi', 'Realistis', NULL, NULL, NULL, NULL, 'T', 'N', NULL, NULL),
('S218', 'K002', 'Kamu melihat sesuatu dari...', 'Kemungkinan', 'Fakta', NULL, NULL, NULL, NULL, 'T', 'N', NULL, NULL),
('S219', 'K002', 'Kamu lebih suka...', 'Konsep', 'Praktik', NULL, NULL, NULL, NULL, 'T', 'N', NULL, NULL),
('S220', 'K002', 'Kamu tertarik pada...', 'Inovasi', 'Tradisi', NULL, NULL, NULL, NULL, 'T', 'N', NULL, NULL),
('S221', 'K002', 'Saat mengambil keputusan kamu...', 'Menggunakan logika', 'Menggunakan perasaan', NULL, NULL, NULL, NULL, 'F', 'T', NULL, NULL),
('S222', 'K002', 'Yang lebih penting...', 'Kebenaran', 'Perasaan orang', NULL, NULL, NULL, NULL, 'F', 'T', NULL, NULL),
('S223', 'K002', 'Kamu lebih...', 'Objektif', 'Empati', NULL, NULL, NULL, NULL, 'F', 'T', NULL, NULL),
('S224', 'K002', 'Saat jujur kamu...', 'Langsung', 'Menjaga perasaan', NULL, NULL, NULL, NULL, 'F', 'T', NULL, NULL),
('S225', 'K002', 'Kamu memilih...', 'Argumen logis', 'Hubungan baik', NULL, NULL, NULL, NULL, 'J', 'T', NULL, NULL),
('S226', 'K002', 'Kamu lebih mengutamakan...', 'Perasaan', 'Logika', NULL, NULL, NULL, NULL, 'J', 'F', NULL, NULL),
('S227', 'K002', 'Kamu mudah...', 'Berempati', 'Berpikir kritis', NULL, NULL, NULL, NULL, 'J', 'F', NULL, NULL),
('S228', 'K002', 'Kamu lebih peduli...', 'Orang lain', 'Kebenaran', NULL, NULL, NULL, NULL, 'J', 'F', NULL, NULL),
('S229', 'K002', 'Kamu lebih suka...', 'Harmoni', 'Debat', NULL, NULL, NULL, NULL, 'P', 'F', NULL, NULL),
('S230', 'K002', 'Kamu mengambil keputusan dengan...', 'Hati', 'Kepala', NULL, NULL, NULL, NULL, 'P', 'F', NULL, NULL),
('S231', 'K002', 'Kamu lebih suka hidup...', 'Teratur', 'Fleksibel', NULL, NULL, NULL, NULL, 'P', 'J', NULL, NULL),
('S232', 'K002', 'Kamu lebih suka...', 'Planning', 'Spontan', NULL, NULL, NULL, NULL, 'P', 'J', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` varchar(10) NOT NULL,
  `nis` varchar(20) NOT NULL,
  `nama` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `umur` int DEFAULT NULL,
  `gender` enum('L','P') DEFAULT NULL,
  `role` enum('admin','siswa') NOT NULL DEFAULT 'siswa',
  `jurusan` varchar(50) DEFAULT NULL,
  `sekolah` varchar(100) DEFAULT NULL,
  `login_type` enum('manual','google','belajar') DEFAULT 'manual',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `last_seen` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `nis`, `nama`, `email`, `password`, `umur`, `gender`, `role`, `jurusan`, `sekolah`, `login_type`, `created_at`, `last_seen`) VALUES
('009c7517', '10243217', 'Featherine Augustus Aurora', 'None', 'scrypt:32768:8:1$fkljbIgFL799m3cx$df9877c90a238b1d5ab4f824ee7fbd464a5ca3bff44060f8afb21c0b1b0e5b42edaf876ba2383579f1b32a8c40823b15c9ccd5f434d4b42f7e292c9d6b8592e1', NULL, 'L', 'siswa', 'MEKATRONIKA', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:55:20', '2026-05-07 08:49:59'),
('0d37999b', '10243213', 'Mitchka Hipa Kayla', NULL, 'scrypt:32768:8:1$qKaoxu3E24auXKug$4c6365e70595e3e86841abd61a72f18513abe072bd833bd2f9e0a80288076b2ee813a6b8006028ec3fafec4d73cdaa2d3847afca9f36d9bd77ead3e9b79a1674', NULL, 'P', 'siswa', 'DKV', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:53:04', '2026-05-05 20:53:04'),
('1e4fb627', '10243210', 'Muhammad Zidane Rudiansyah ', NULL, 'scrypt:32768:8:1$dSTj6F91sGm25psG$ffd474d1a56830c6114af774acf6b10c603cb728e6b96211865bdadea4f530993b89dad90c84672e33630ad48a3ac6c5d6169e16a7576ba9f0799b76e45f38f3', NULL, 'L', 'siswa', 'PPLG', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:52:14', '2026-05-08 13:02:29'),
('2b5f3411', '10243211', 'Rasyad Sakhiy Zahran', NULL, 'scrypt:32768:8:1$nPtyB7JkZ49Jam4y$7477a880d4e42caef511b1a77fcec8240fb0bc467bd2c4b080476cd9101f37d95d83b784c41bd5ceeb32d60e1ff50643078b484c357196b8e39df74bccd4febb', NULL, 'L', 'siswa', 'PPLG', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:52:30', '2026-05-05 20:52:30'),
('34da359f', '123', 'renri', NULL, 'scrypt:32768:8:1$wBiMIvwOZQi8exeZ$6d2ecbc0efacfe9322e31247064ce64050cfcf363a5316346c51112d4aed217ce3910352874ce5e5fee7146312e075edf3ec4e8ecd7355ad33f2d31cc7d8cb55', NULL, NULL, 'admin', NULL, NULL, 'manual', '2026-05-07 02:23:05', '2026-05-07 09:44:29'),
('56418188', '10243212', 'Valencia Julie Fasila', NULL, 'scrypt:32768:8:1$F2oxRZAMKaPDB77Y$6595c5aa1ee26a2541505938663d3dca0cbf1f57585f2ee87efbdb9829b4c1119ec6c7b51a18de16720db13e69508b4ad1c9b072a04aab8615294a7e410eb898', NULL, 'P', 'siswa', 'DKV', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:52:46', '2026-05-05 20:52:46'),
('79a941a4', '10243214', 'Lutfi Halimawan', NULL, 'scrypt:32768:8:1$ZcsWWF7IxHdsWHmR$63dfe9c0f623350c33cf37fee5584c8b97e8a215277724396dfd6133d1efccb5d07d60e8bd69ad0fbe82fe48ece15d46ea4fd9457775c0303190ff03a7b29373', NULL, 'L', 'siswa', 'ANIMASI', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:53:25', '2026-05-05 20:53:25'),
('7a97ad7d', '10243221', 'Nauval Jaya Kusuma', NULL, 'scrypt:32768:8:1$0nkKt8bYRuwYZAUO$3f8aa077690374d44fb7cbc01901f5be198fa522e175f3de57a28bab27c7058ccabdd3bf437ec42fcb1a58ce669e5a989bf289b7a60f73a9a84276c99c119ad4', NULL, 'L', 'siswa', 'MESIN', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:57:16', '2026-05-05 20:57:16'),
('819f5cae', '10243215', 'Maliq Darma Hidayah', NULL, 'scrypt:32768:8:1$VlaHyJcB9kbndGbt$8ad903a6d4d41f9c082ba156f917fbe21cb359b945a75fe7c77321ff263ffb3078fbd81299ac816862eb8871026ec231a8c68bb45baaf364c44e7c5313706f8f', NULL, 'L', 'siswa', 'ANIMASI', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:53:43', '2026-05-05 20:53:43'),
('99aebebd', '10243218', 'Sai Akuto', NULL, 'scrypt:32768:8:1$ThSUJt7wgP5JwCiq$b0f499ea936f0e3a9e76b082619ab713de36c36a15ba09f7d65001dbe285736369bccf579f1b6741e82ffd87e2caa2bfe0945f7b70b511de79f356095b5695d2', NULL, 'L', 'siswa', 'KIMIA', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:55:40', '2026-05-05 20:55:40'),
('a8a3efb1', '10243220', 'Savero Bintang Banu Zahran', NULL, 'scrypt:32768:8:1$LbJpCoAlOE6oZA30$e02be9c9fdf7de6b34a0737f5d11799071c8832426efeef16dfd1fd997eaa4dd53af45eb6d6550e9795c9330232ca08fdc21b9acfa8d112540cd3ca6b66d1eaf', NULL, 'L', 'siswa', 'MESIN', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:56:51', '2026-05-05 20:56:51'),
('ADM02', 'ADM02', 'Admin SMKN 2', 'admin_baru@smkn2.com', 'scrypt:32768:8:1$DFiQGDBNlVQyUul4$02a6d8458270b4a0a7fe0a4ee87476f0c7533745fbe6b607589934cef23ee01b87623b5bad393c24cdfbe6c2e78dccf011626c24b661d57e192220cca258c7df', 25, 'L', 'admin', 'TI', 'SMKN 2', 'manual', '2026-04-17 15:46:55', '2026-05-08 13:24:50'),
('ae943593', '10243219', 'Raditya Savero', NULL, 'scrypt:32768:8:1$8oZGHaaeUOCVnZ5J$df61076c67cd385a11d7faea7b99b0540882d0907c4ff16077c4a70cfc6a2c963337e894d8c49da12ed8b4ed1caeab2fa1df7c07e6462b7859661a858b700c7d', NULL, 'L', 'siswa', 'KIMIA', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:55:59', '2026-05-05 20:55:59'),
('fc27e148', '10243216', 'Naisha Asyifa Aurelia', NULL, 'scrypt:32768:8:1$vto5JV0mHvg6mYMM$00b0c9f8dfbd506c2c942bb67440c2548054c69f4b9daed63021866ba87e4fcd48036e632d443eddc7473eb77c4f01fe86a413f60dda6fe79a96017bb9e12e3e', NULL, 'P', 'siswa', 'MEKATRONIKA', 'SMKN 2 Cimahi', 'manual', '2026-05-05 13:55:04', '2026-05-05 20:55:04');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `hasil`
--
ALTER TABLE `hasil`
  ADD PRIMARY KEY (`id_hasil`),
  ADD KEY `id_user` (`id_user`),
  ADD KEY `id_kategori` (`id_kategori`),
  ADD KEY `idx_test_id` (`test_id`);

--
-- Indexes for table `jawaban_user`
--
ALTER TABLE `jawaban_user`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `kategori`
--
ALTER TABLE `kategori`
  ADD PRIMARY KEY (`id_kategori`);

--
-- Indexes for table `log_aktivitas`
--
ALTER TABLE `log_aktivitas`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `soal`
--
ALTER TABLE `soal`
  ADD PRIMARY KEY (`id_soal`),
  ADD KEY `id_kategori` (`id_kategori`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nisn` (`nis`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `hasil`
--
ALTER TABLE `hasil`
  MODIFY `id_hasil` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=75;

--
-- AUTO_INCREMENT for table `jawaban_user`
--
ALTER TABLE `jawaban_user`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8503;

--
-- AUTO_INCREMENT for table `log_aktivitas`
--
ALTER TABLE `log_aktivitas`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=134;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `hasil`
--
ALTER TABLE `hasil`
  ADD CONSTRAINT `hasil_ibfk_1` FOREIGN KEY (`id_user`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `hasil_ibfk_2` FOREIGN KEY (`id_kategori`) REFERENCES `kategori` (`id_kategori`);

--
-- Constraints for table `soal`
--
ALTER TABLE `soal`
  ADD CONSTRAINT `soal_ibfk_1` FOREIGN KEY (`id_kategori`) REFERENCES `kategori` (`id_kategori`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
