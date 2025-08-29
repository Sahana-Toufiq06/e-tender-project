-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Aug 29, 2025 at 02:21 AM
-- Server version: 9.1.0
-- PHP Version: 8.3.14

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `company`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin_notifications`
--

DROP TABLE IF EXISTS `admin_notifications`;
CREATE TABLE IF NOT EXISTS `admin_notifications` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `bid_id` int DEFAULT NULL,
  `message` text,
  `is_read` tinyint(1) DEFAULT '0',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `admin_notifications`
--

INSERT INTO `admin_notifications` (`id`, `user_id`, `bid_id`, `message`, `is_read`, `created_at`) VALUES
(1, 7, 10, 'no documents is submitted', 1, '2025-05-10 01:30:37'),
(2, 7, 10, 'no documents is submitted', 1, '2025-05-10 01:30:38'),
(3, NULL, 13, 'document not found ', 0, '2025-05-10 02:49:44'),
(4, NULL, 13, 'document not found ', 0, '2025-05-10 02:50:07'),
(5, NULL, 13, 'document not found ', 0, '2025-05-10 02:50:13'),
(6, NULL, 13, 'document not found ', 0, '2025-05-10 02:50:59'),
(7, NULL, 13, 'NO DOUCMENTS RECIEVED ', 0, '2025-05-10 02:51:32'),
(8, NULL, 35, 'invalid documebnts', 0, '2025-05-16 20:21:36'),
(9, NULL, 32, 'not valid', 0, '2025-05-16 20:22:21'),
(10, NULL, 10, 'no documents are provided ', 0, '2025-05-16 20:30:05'),
(11, NULL, 36, 'valid only 70%', 0, '2025-05-16 20:32:01'),
(12, 14, 35, 'no documents ', 1, '2025-05-18 01:23:15'),
(13, 14, 34, 'Congratulations! Your bid has been accepted.', 1, '2025-05-18 01:24:15'),
(14, 14, 34, 'Congratulations, your doc  are been valid', 1, '2025-05-18 01:30:14'),
(15, 15, 27, 'Your bid has been accepted.', 0, '2025-05-19 20:57:17'),
(16, 9, 40, 'Your bid has been accepted.', 0, '2025-05-21 13:14:55'),
(17, 8, 41, 'Your bid has been accepted.', 0, '2025-05-21 13:15:07'),
(18, 14, 42, 'your doc has been accepted', 1, '2025-05-21 13:15:44'),
(19, 18, 43, 'documents are invalid', 1, '2025-05-21 16:24:33'),
(20, 17, 37, 'Invalid documents', 1, '2025-07-06 19:07:51'),
(21, 20, 45, 'Bid status updated to Pending.', 1, '2025-07-13 20:22:13');

-- --------------------------------------------------------

--
-- Table structure for table `bids`
--

DROP TABLE IF EXISTS `bids`;
CREATE TABLE IF NOT EXISTS `bids` (
  `Id` int NOT NULL AUTO_INCREMENT,
  `tender_id` int NOT NULL,
  `vendor_id` int NOT NULL,
  `bid_amount` varchar(50) DEFAULT NULL,
  `time_required` varchar(20) NOT NULL,
  `submission_date` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `uploaded_doc` varchar(255) NOT NULL,
  `preference` varchar(255) NOT NULL,
  `Engineering` varchar(50) NOT NULL,
  `doc_status` varchar(20) DEFAULT NULL,
  `confidence_score` float DEFAULT NULL,
  `admin_decision` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`Id`)
) ENGINE=MyISAM AUTO_INCREMENT=46 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `bids`
--

INSERT INTO `bids` (`Id`, `tender_id`, `vendor_id`, `bid_amount`, `time_required`, `submission_date`, `uploaded_doc`, `preference`, `Engineering`, `doc_status`, `confidence_score`, `admin_decision`) VALUES
(4, 0, 8, '100000', '56', '2025-03-23 17:11:34', '', '', '', NULL, NULL, NULL),
(10, 2, 7, '100000', '18', '2025-03-25 17:14:07', '', '', '', NULL, NULL, 'Rejected'),
(26, 13, 9, '300000', '200', '2025-04-17 22:01:59', 'wal.jpg', '', '', NULL, NULL, NULL),
(24, 0, 9, '300000', '200', '2025-04-17 21:44:32', 'wallpaper.jpg', '', '', NULL, NULL, NULL),
(13, 4, 7, '890000', '200', '2025-03-26 20:18:23', '', '', '', NULL, NULL, 'Rejected'),
(31, 22, 16, '65456', '12', '2025-05-13 19:34:23', 'wal.jpg', '', '', NULL, NULL, NULL),
(25, 4, 9, '300000', '200', '2025-04-17 22:01:17', 'wal.jpg', '', '', NULL, NULL, NULL),
(16, 6, 10, '450000', '180', '2025-03-27 15:12:17', '', '', '', NULL, NULL, NULL),
(20, 12, 4, '7600000', '200', '2025-04-17 21:11:03', 'gallery-6.jpg', '', '', NULL, NULL, NULL),
(27, 15, 15, '7600000', '200', '2025-05-08 03:33:26', 'sahana_letter.docx', '', '', NULL, NULL, 'Rejected'),
(28, 16, 15, '250000', '65', '2025-05-08 19:35:19', 'WhatsApp_Image_2025-05-07_at_9.33.14_PM.jpeg', '', '', NULL, NULL, NULL),
(29, 22, 13, '2000000', '200', '2025-05-08 20:10:13', 'Documentsverify.docx', '', '', NULL, NULL, 'Accepted'),
(30, 16, 14, '890000', '65', '2025-05-08 20:37:07', 'Documentsverify.docx', '', '', NULL, NULL, 'Accepted'),
(32, 22, 14, '70', '500 ', '2025-05-15 20:22:50', 'adminPicture.docx', 'additional preference ', '', NULL, NULL, 'Rejected'),
(33, 22, 17, '67 crores', '450', '2025-05-15 21:29:48', 'Documentsverify.docx', 'not specified ', '', NULL, NULL, NULL),
(34, 5, 14, '256 crore', '200 days', '2025-05-16 17:43:37', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Accepted'),
(35, 15, 14, '246 crore', '200 days', '2025-05-16 20:19:47', '733635.png', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Rejected'),
(36, 15, 7, '246 crore', '200 days', '2025-05-16 20:31:01', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Accepted'),
(37, 16, 17, '200 crore', '400 days', '2025-05-18 03:59:31', 'Doc3.docx', 'No specific preference Im satisfied with existing one ', 'carpenter', NULL, NULL, 'Rejected'),
(38, 4, 18, '600 crore ', '150 days', '2025-05-18 04:06:25', 'wal_7.jpg', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Architect', NULL, NULL, NULL),
(39, 22, 19, '120 crore', '300 days', '2025-05-18 04:27:25', 'adminPicture.docx', 'not specific preference ', 'Civil Engineer', NULL, NULL, NULL),
(40, 15, 9, '560 crore ', '350 days ', '2025-05-19 03:22:57', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Rejected'),
(41, 15, 8, '378 crore ', '550 days ', '2025-05-19 03:25:42', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Rejected'),
(42, 2, 14, '378 crore ', '550 days ', '2025-05-19 04:14:07', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Accepted'),
(43, 5, 18, '290 crore', '500 days', '2025-05-21 16:21:17', 'wal_7.jpg', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Rejected'),
(44, 15, 20, '770cr', '1year', '2025-07-06 19:23:08', 'last_page_reports.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Rejected'),
(45, 25, 20, '600 crore ', '750 days', '2025-07-13 20:21:24', 'Documentsverify.docx', 'Use of high-quality bitumen or concrete (specify grade).  Use of eco-friendly or recycled materials where applicable', 'Civil Engineer', NULL, NULL, 'Pending');

-- --------------------------------------------------------

--
-- Table structure for table `tenders`
--

DROP TABLE IF EXISTS `tenders`;
CREATE TABLE IF NOT EXISTS `tenders` (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(50) NOT NULL,
  `description` text,
  `end_date` date NOT NULL,
  `amount` varchar(50) DEFAULT NULL,
  `status` varchar(20) NOT NULL DEFAULT 'open',
  `bid_winner_id` int DEFAULT NULL,
  `deadline` date DEFAULT NULL,
  `image1` varchar(255) DEFAULT NULL,
  `image2` varchar(255) DEFAULT NULL,
  `image3` varchar(255) DEFAULT NULL,
  `sqft` int DEFAULT NULL,
  `location` varchar(255) DEFAULT NULL,
  `qualification` text,
  `additional_info` text,
  `bid_history` text,
  `long_description` text,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=27 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tenders`
--

INSERT INTO `tenders` (`id`, `title`, `description`, `end_date`, `amount`, `status`, `bid_winner_id`, `deadline`, `image1`, `image2`, `image3`, `sqft`, `location`, `qualification`, `additional_info`, `bid_history`, `long_description`) VALUES
(2, 'Namma metro', 'The Namma Metro Tender invites bids for the construction and development of metro infrastructure under Phase 3 of the Bangalore Metro Rail Project. This includes civil works, track laying, station development, and associated electrical and signaling systems.The Bangalore Metro Rail Corporation Limited (BMRCL) has invited bids under Phase 3 of the Namma Metro project for the design and construction of new elevated metro corridors, stations, and allied infrastructure. The objective is to improve mass rapid transit connectivity in the city through state-of-the-art metro systems.', '2025-06-24', '650 crores', 'closed', 14, '0000-00-00', 'METRO1.jpg', 'metro2.jpg', 'metro4.jpg', 10500, '(Near Wipro Campus, Sarjapur Main Road, Bengaluru, Karnataka)', 'Experience: At least 10 years of experience in urban metro or railway infrastructure projects.  Project Completion: At least one completed metro or infrastructure project valued at ₹600 Crores or more in the past 7 years.', 'Tender ID: NMRCL/PH-3/CIVIL/2025/07   Location: Bangalore, Karnataka   Project Duration: 36 months   EMD (Earnest Money Deposit): ₹25 Crores   Tender Type: EPC (Engineering, Procurement, and Construction)   Document Fee: ₹50,000 (Non-refundable)  Contact Email: tender.sphere@nammametro.in   Help Desk: +91-80-2222-8888', 'Bid Opening Date: 11th April 2025  Bid Closing Date: 24th June 2025  Total Bids Received: 6  Participating Companies: L&T Infrastructure, Afcons, Tata Projects, NCC Limited, Simplex Infra, JMC Projects  Lowest Bid: ₹580 Crores (Afcons)  Highest Bid: ₹635 Crores (JMC Projects)  Bid Status: Evaluation in Progress', 'The Namma Metro Phase 3 project aims to further expand Bangalore\'s metro network to reduce urban congestion and improve public transport accessibility. BMRCL has initiated this tender to construct a 25 km elevated corridor with 18 metro stations along critical routes that currently lack mass transit options.  The project includes civil works for viaducts, foundations, and station superstructures, along with provisions for track laying, signaling systems, power supply, passenger amenities, and integrated safety infrastructure. The development will incorporate green building practices such as solar panel installations, energy-efficient lighting, and rainwater harvesting systems.  Once completed, this metro corridor is expected to serve over 5 lakh commuters daily, providing faster, safer, and eco-friendly transportation options. It will connect major residential, commercial, and tech hub zones, significantly boosting Bangalore\'s infrastructure capacity and contributing to the city\'s smart mobility goals.'),
(12, 'Airport Expansion', 'The Airports Authority of India (AAI) invites tenders for the expansion of the passenger terminal and associated infrastructure at [City Name] International Airport. This project includes terminal enlargement, new taxiways, airside upgrades, and enhanced passenger facilities to meet the growing demand in air travel.', '2025-05-27', '2500 crore', 'closed', 0, '0000-00-00', 'AIRPORT.jpg', 'airport1.jpg', 'airport3.jpg', 6000, '(Located near Erumely, on the Kottayam–Pathanamthitta district border)', 'Experience: Minimum of 10 years in executing airport or large-scale infrastructure projects.  Project Completion: At least one completed airport terminal or similar infrastructure project valued at ₹800 Crores or more in the past 7 years.', 'Tender ID: AAI/AIRPORT-EXP/2025/INTL-EXP/01  Project Location: [City Name] International Airport, India  Scope of Work: Terminal expansion (Phase 2), new apron construction, automated baggage handling, fire & safety systems upgrade, airfield ground lighting (AGL)  Project Duration: 42 months', 'Tender Issue Date: 15th May 2025  Pre-Bid Meeting Date: 25th May 2025  Bid Closing Date: 27th July 2025  Total Bids Received: 5  Bidders: Larsen & Toubro, GMR Infrastructure, Shapoorji Pallonji, Tata Projects, HCC  Lowest Bid: ₹2,150 Crores (GMR Infrastructure)  Highest Bid: ₹2,380 Crores (Shapoorji Pallonji)', 'The Airports Authority of India (AAI) has initiated this major airport expansion project to cater to the rapidly increasing passenger traffic and cargo movement. The expansion will double the terminal’s capacity, add new runways and taxiways, improve aircraft handling systems, and integrate smart technologies to enhance operational efficiency.  The project encompasses terminal building extension with modular architectural design, smart check-in kiosks, automated baggage handling, sustainable HVAC systems, high-speed Wi-Fi, security infrastructure, fire safety upgrades, and expansion of airside operations such as apron areas and ground lighting systems.  This modernized infrastructure will align with international standards and ensure world-class passenger experience. It also aims to support AAI\'s long-term strategy of making India a global aviation hub while adhering to green building norms, energy conservation methods, and carbon emission controls.'),
(4, 'Shopping complex', 'The Urban Development Authority invites sealed bids for the construction of a state-of-the-art Shopping Complex in the heart of [City Name]. The project includes the construction of commercial shops, a multiplex, parking structures, food court, landscaping, and integrated smart systems.', '2025-05-29', '520 crore ', 'closed', 0, '0000-00-00', 'complex1.jpg', 'COMPLEX.jpg', 'complex2.jpg', 5000, 'Located along the bustling Old Mahabalipuram Road (OMR) Chennai', 'Experience: Minimum 8 years in commercial or retail infrastructure projects.  Project Completion: At least one completed shopping mall or commercial complex project valued at ₹250 Crores or more in the last 5 years.', 'Tender ID: UDA/SHOP-COMPLEX/2025/SC-Phase1  Project Location: Central Business District, [City Name]  Scope of Work: Construction of a 5-floor shopping complex with 120+ retail units, multiplex (4 screens), basement parking (300+ vehicles), food court, escalators, HVAC systems  Project Duration: 24 months', 'Tender Issued: 1st May 2025  Pre-Bid Meeting: 10th May 2025  Bids Received: 6  Bidding Companies: L&T Realty, Prestige Infra, Sobha Developers, DLF Projects, Godrej Infra, Brigade Group  Lowest Bid: ₹480 Crores (Prestige Infra)  Highest Bid: ₹525 Crores (DLF Projects)', 'The Urban Development Authority’s initiative to build a modern shopping complex is aimed at boosting economic activity, generating employment, and providing a smart retail experience to the citizens of [City Name]. The complex will serve as a premium commercial space for local and national brands, equipped with top-tier amenities and green infrastructure.  The design includes 5 floors of retail spaces, a multiplex with four screens, a large food court area, underground parking for over 300 vehicles, multiple entry/exit points, escalators, lifts, energy-efficient lighting, and central air-conditioning. The facility will also feature digital signage, surveillance systems, and rooftop solar panels to ensure sustainability.  This project is aligned with the Smart Cities Mission and aims to create a vibrant urban space that promotes shopping, leisure, and entertainment in a secure and energy-efficient environment.'),
(5, 'Road Maintainance', 'The Public Works Department (PWD) invites tenders for the routine and periodic maintenance of major arterial and sub-arterial roads in [District/City Name]. The scope includes pothole repairs, resurfacing, drainage clearing, signage updates, and safety enhancements over a contract period of 2 years.', '2025-06-27', '250 crore ', 'closed', 0, '0000-00-00', 'road1.jpg', 'road2.jpg', 'ROAD.jpg', 2000, 'Hyderabad Municipal Corporation area,city center, Telangana ', 'Experience: At least 5 years in road construction or highway maintenance.  Project Completion: At least two road maintenance or resurfacing projects of value ₹50 Crores or above each in the last 5 years.', 'Tender ID: PWD/ROAD-MAINT/2025/RM-04  Project Location: [Hyderabad], State of [Telangana]  Scope of Work: Road patching, resurfacing, curb fixing, signage, lane markings, storm water drain maintenance, footpath repair  Project Duration: 24 months (extendable by 6 months)', 'Tender Issued: 11th May 2025  Pre-Bid Meeting: 17th May 2025  Bids Received: 8  Bidders: L&T, KNR Constructions, Dilip Buildcon, Ashoka Buildcon, Sadbhav Infra, IRB Infra, NCC, JMC Projects  Lowest Bid: ₹195 Crores (KNR Constructions)  Highest Bid: ₹220 Crores (IRB Infra)', 'This road maintenance tender is a key part of the Public Works Department’s strategy to improve the lifespan and quality of road networks in [District/City Name]. The project covers over 250 km of major and minor roads, ensuring timely repairs, safe driving conditions, and water logging prevention during monsoons.  The scope includes crack sealing, pothole repairs, asphalt resurfacing, repainting of lane markings, shoulder repairs, footpath tiling, and upkeep of pedestrian signage. Contractors are also expected to maintain proper traffic management during works and adhere to safety standards.  The project adopts smart monitoring tools including GPS tracking for work vehicles, digital work logs, and performance-based inspections. Environmental responsibility is also emphasized through material recycling and sustainable disposal of road debris.  This tender represents a significant step in building long-term, resilient road infrastructure to support economic growth and road safety initiatives under the state’s urban development program.'),
(13, 'Bridge Construction', 'The State Infrastructure Development Corporation invites tenders for the construction of a four-lane reinforced concrete bridge across the [River/Canal Name] in [Location]. The project aims to improve regional connectivity and reduce travel time by linking major highways and urban centers.', '2025-08-21', '890 crore', 'open', 0, '0000-00-00', 'bridge3.jpg', 'bridge2.jpeg', 'bridge1.jpeg', 6000, 'Near Kyatsandra, Tumakuru City, Karnataka', 'Experience: Minimum 10 years in large-scale civil infrastructure projects, with specific experience in bridge construction.  Project Completion: At least two completed bridge projects of value ₹300 Crores or more within the last 7 years.', 'Tender ID: SIDC/BRIDGE-CONST/2025/BG-07  Project Location: [Exact GPS Coordinates or Nearest City], [State Name]  Scope of Work: Piling, RCC superstructure, river training works, approach roadworks, pedestrian paths, lighting, and safety barriers  Project Duration: 30 months  EMD (Earnest Money Deposit): ₹20 Crores  Tender Type: EPC (Engineering, Procurement & Construction)  Document Fee: ₹25,000 (Non-refundable)', 'Tender Issued: 1st May 2025  Pre-Bid Meeting: 10th June 2025  Bids Received: 5  Participating Firms: Afcons Infrastructure, L&T, Simplex Infrastructures, HCC, Gammon India  Lowest Bid: ₹720 Crores (Afcons Infrastructure)  Highest Bid: ₹765 Crores (Gammon India)', 'The proposed bridge construction across the [River/Canal Name] is a flagship initiative to enhance regional infrastructure under the Smart Connectivity Corridor Program. Designed as a four-lane, 1.8 km long reinforced concrete bridge with modern engineering techniques, it will connect [Highway A] with [Highway B], benefiting over 500,000 commuters.  The structure includes deep foundation piling, precast segments, anti-corrosion treatments, seismic resistance features, and dedicated pedestrian walkways. The project also covers approach road improvements (6.5 km), slope protection, stormwater drainage, and automated lighting.  The bridge will significantly ease traffic congestion, reduce fuel consumption, and serve as a critical lifeline during monsoon flooding. Sustainability goals are addressed through material optimization, green construction practices, and continuous environmental monitoring.  Once complete, this bridge will not only enhance trade and travel in the region but also stand as a benchmark for durable and efficient bridge engineering.'),
(14, 'Scientific storage godown', 'The Department of Agriculture invites bids for the construction of a scientific storage godown facility in [Location]. The facility will be equipped with temperature and humidity control systems to ensure optimal preservation of agricultural produce, seeds, and fertilizers.', '2025-09-03', '76 crore', 'open', 0, '0000-00-00', 'godown1.jpg', 'godown2.jpg', 'godown3.jpg', 2000, 'Kalachauki, Mahul, Chembur, Mumbai, Maharashtra', 'Experience: Minimum 7 years in constructing cold storage or scientific warehouse facilities.  Project Completion: At least two completed projects of cold storage or controlled-atmosphere warehouses valued at ₹100 Crores or above in the last 5 years.', 'Tender ID: DOA/STORAGE-GODOWN/2025/SCG-02  Project Location: [District/City], [State]  Scope of Work: Construction of 15,000 sq.ft. temperature and humidity-controlled godown with advanced insulation, HVAC systems, fire safety, and pest control mechanisms  Project Duration: 18 months  EMD (Earnest Money Deposit): ₹8 Crores  Tender Type: Turnkey Project  Document Fee: ₹20,000 (Non-refundable)', 'Tender Issue Date: 1st June 2025  Pre-Bid Meeting Date: 10th June 2025  Bids Received: 4  Participating Firms: Blue Star Ltd., Voltas Ltd., Bharat Refrigeration Corp., Godrej Storage Solutions  Lowest Bid: ₹65 Crores (Blue Star Ltd.)  Highest Bid: ₹110 Crores (Godrej Storage Solutions)', 'This scientific storage godown project aims to enhance the shelf life and quality of agricultural commodities through modern cold storage technology. The facility will feature insulated panels, automated temperature and humidity control systems, fire detection and suppression systems, and pest management.  The godown will support controlled-atmosphere storage for perishable items, seeds, and fertilizers, reducing post-harvest losses significantly. Energy-efficient HVAC units and solar power integration will be incorporated to promote sustainability.  The construction will comply with national and international standards for cold storage, ensuring safety, hygiene, and operational efficiency. The project will contribute to strengthening the agricultural supply chain and boosting farmers’ income by preserving produce quality.'),
(15, 'Appartment', 'The City Housing Board invites bids for the construction of a multi-storey residential apartment complex in [City Name]. The project aims to provide modern, affordable, and sustainable housing with all essential amenities for urban residents.', '2025-05-23', '860 crore', 'closed', 7, '0000-00-00', 'apartment1.jpg', 'apartment2.jpeg', 'apartment3.jpg', 6000, ' Central Delhi, near Connaught Place, New Delhi, India', 'Experience: Minimum 8 years in residential building construction.  Project Completion: At least three completed apartment or housing projects each valued above ₹100 Crores within the last 7 years.', 'Tender ID: CHB/APT-CONST/2025/APT-03  Project Location: [City], [State]  Scope of Work: Construction of 10 residential blocks, each with G+12 floors, comprising 400+ flats, common areas, parking, landscaped gardens, and amenities like gym, clubhouse, and children’s play area.  Project Duration: 30 months  EMD (Earnest Money Deposit): ₹15 Crores  Tender Type: Lump Sum Contract  Document Fee: ₹20,000 (Non-refundable)', 'Tender Issued: 5th March 2025  Pre-Bid Meeting: 1st April 2025  Bids Received: 7  Participating Firms: Sobha Developers, Prestige Group, Brigade Group, L&T Realty, Puravankara, DLF, Mahindra Lifespace  Lowest Bid: ₹920 Crores (Brigade Group)  Highest Bid: ₹980 Crores (DLF)', 'The proposed apartment complex by the City Housing Board is designed to offer high-quality urban living with emphasis on sustainability and community welfare. The project consists of 10 blocks of multi-storey buildings, featuring spacious flats ranging from 1 to 4 BHK configurations.  Modern architectural design with earthquake-resistant structures, energy-efficient HVAC systems, rainwater harvesting, solar lighting in common areas, and smart home features will be incorporated. Amenities include landscaped gardens, dedicated parking, a clubhouse, gymnasium, children’s play zones, and 24/7 security systems.  The project aims to deliver affordable housing with a focus on quality construction and green building principles, contributing to the city’s urban development goals and improving residents’ quality of life.'),
(16, 'Office Furniture', 'The Government Procurement Department invites tenders for the supply and installation of office furniture across various government offices in [City/State]. The contract covers ergonomic and modular furniture solutions including desks, chairs, storage units, and conference room setups.', '2025-10-17', '160 crore', 'open', 0, '0000-00-00', 'OFFICE.png', 'office2.jpg', 'office3.jpg', 0, 'Hinjewadi, Pune, Maharashtra, India', 'Experience: Minimum 5 years in supplying and installing office furniture for large organizations.  Project Completion: At least three projects of value ₹10 Crores or more in the last 5 years.', 'Tender ID: GPD/OFFICE-FURNITURE/2025/OF-01  Project Location: Multiple Government Offices, [City/State]  Scope of Work: Supply, delivery, and installation of ergonomic office chairs, desks, filing cabinets, conference tables, and storage units.  Contract Duration: 12 months (with option to extend)  EMD (Earnest Money Deposit): ₹50 Lakhs  Tender Type: Supply and Installation Contract  Document Fee: ₹5,000 (Non-refundable)', 'Tender Issued: 15th May 2025  Pre-Bid Meeting: 25th May 2025  Bids Received: 6  Participating Firms: Godrej Interio, Featherlite, Wipro Furniture, Durian, Nilkamal, HNI India  Lowest Bid: ₹12 Crores (Godrej Interio)  Highest Bid: ₹14 Crores (Durian)', 'This tender invites experienced suppliers to provide and install high-quality office furniture designed for ergonomics, durability, and aesthetics. The project includes furnishing multiple government office buildings with modern desks, adjustable chairs, filing cabinets, conference tables, and storage solutions to enhance workspace productivity and comfort.  All furniture must comply with national ergonomic standards and use sustainable materials wherever possible. Installation will be coordinated to minimize disruption of office activities, with comprehensive after-sales support and warranty.  Successful bidders will contribute to creating efficient, safe, and pleasant work environments, aligned with the government’s modernization and sustainability initiatives.'),
(25, 'Development and Operation of Amusement Theme Park', 'The Karnataka Tourism Department invites proposals for the development and operation of a world-class amusement theme park in Yelahanka, Bengaluru. The project will span approximately 15 acres (653,400 sqft) and follow a Public-Private Partnership (PPP) model. The park should include international-standard rides, a water park, food courts, and entertainment zones. The bidder will be responsible for design, construction, and full operations. The goal is to boost tourism, create jobs, and offer a premier recreational experience in Bengaluru.', '2025-11-03', '122 crore', 'Open', NULL, NULL, 'theme-park1.jpg', 'theme-park2.jpg', 'theme-park3.jpg', 653, 'Yelahanka, Bengaluru, Karnataka, India', 'At least 5 years of experience in amusement park development or management.  Turnover of ₹10 Crores or more in the last 3 years.  Successfully completed at least one similar project of ₹15 Crores or more.  No blacklisting or ongoing legal disputes with government agencies.', 'Land lease: 30 years under PPP model  Revenue Share: 15% of gross annual revenue to authority  Required clearances: Environmental, Urban Planning, Safety  All amusement equipment must comply with BIS/ISO standards', 'Three bids were received for the theme park tender. RideLand Developers submitted the highest bid of ₹56 Crores and has been selected as the preferred bidder after meeting all technical and financial qualifications. FunGalaxy Pvt Ltd offered a competitive bid of ₹52 Crores, which is currently under review by the evaluation committee. However, MegaRides India submitted a bid of ₹48 Crores, but their proposal was disqualified due to non-compliance with key technical criteria during the initial scrutiny phase.', 'The Government of Karnataka, through its Tourism Department, is seeking proposals from eligible private developers to design, build, finance, operate, and maintain a world-class amusement theme park at Yelahanka, Bengaluru. Spread across 15 acres (approximately 653,400 sqft), the project will be awarded under a Public-Private Partnership (PPP) model on a long-term lease basis.  The proposed park should serve as a major tourist attraction and must include:  A minimum of 10 international-standard amusement rides  A modern water park section with wave pools and slides  VR and indoor gaming zones  Themed restaurants, retail spaces, and food courts  Ample parking and pedestrian-friendly layout  Sustainable infrastructure with provisions for solar energy, waste management, and water recycling  The selected bidder will be responsible for obtaining all necessary approvals, executing end-to-end construction, ensuring safety compliance, and managing daily operations. The construction must be completed within 18 months from the signing of the agreement.  The project aims to create a vibrant entertainment hub that enhances the city’s recreational landscape while generating employment and tourism-driven revenue for the region.');

-- --------------------------------------------------------

--
-- Table structure for table `tender_qa`
--

DROP TABLE IF EXISTS `tender_qa`;
CREATE TABLE IF NOT EXISTS `tender_qa` (
  `id` int NOT NULL AUTO_INCREMENT,
  `tender_id` int DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  `question` text,
  `answer` text,
  `status` varchar(10) DEFAULT 'pending',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `answered_at` timestamp NULL DEFAULT NULL,
  `is_notified` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `tender_qa`
--

INSERT INTO `tender_qa` (`id`, `tender_id`, `user_id`, `question`, `answer`, `status`, `created_at`, `answered_at`, `is_notified`) VALUES
(1, 16, 10, 'where is the location', 'chennai', 'answered', '2025-04-20 04:51:41', '2025-04-20 04:58:13', 1),
(2, 15, 9, 'May I get more information on this like(purpose,budget)', 'yeah sure, please fell free to contact us through the email or phone number provided', 'answered', '2025-04-20 05:58:58', '2025-04-20 06:00:35', 1),
(3, 16, 8, 'what kind of material you required us to use', 'preferable would be plywood focusing more on the quality is important  ', 'answered', '2025-04-20 06:13:05', '2025-04-20 06:15:52', 1),
(4, 14, 14, 'can You please tell the Sq ft??', 'approximately its 2500Sqft', 'answered', '2025-04-20 06:25:50', '2025-04-20 06:27:06', 1),
(5, 14, 14, 'can you tell me the location', 'Chennai', 'answered', '2025-04-20 06:36:44', '2025-04-20 06:37:37', 1),
(6, 15, 7, 'Tell me more details about this.so,I can have more clarity', 'yeah sure, constrsuction must take place in whitefield bengaluru and the designing of interior and exterior is more important it should be a modernized appartments there are reference images given you can look through that..for more clarity          THANK YOU....', 'answered', '2025-04-20 19:08:21', '2025-04-20 19:11:32', 1),
(7, 16, 7, 'give me more details', 'yeah sure, please fell free to contact us', 'answered', '2025-04-22 15:27:31', '2025-04-22 15:28:56', 1),
(8, 23, 9, 'where is the location ', ' bengaluru', 'answered', '2025-04-22 18:53:51', '2025-04-22 18:54:04', 1),
(19, 2, 16, 'what is the cost', '2334454', 'answered', '2025-05-13 19:37:17', '2025-05-13 19:37:35', 1),
(18, 5, 7, 'is it closed ', NULL, 'pending', '2025-05-10 03:10:51', NULL, 0),
(13, 14, 9, 'can u tell me the location please??', 'kerala ', 'answered', '2025-05-05 17:58:00', '2025-05-05 17:58:45', 1),
(14, 14, 9, 'give me more details ', ' sure, please feel free to contact us ', 'answered', '2025-05-05 18:10:50', '2025-05-05 18:11:26', 1),
(22, 15, 20, 'what are the benefits of this tender\r\n', 'you will be having 20%of profit this ', 'answered', '2025-07-06 19:18:28', '2025-07-06 19:19:23', 1),
(20, 22, 17, 'LOCATION ', 'KERALA', 'answered', '2025-05-16 20:13:58', '2025-05-16 20:14:16', 1),
(21, 2, 14, 'where is the location ', 'kerala ', 'answered', '2025-05-18 01:22:13', '2025-05-18 01:22:31', 1),
(23, 25, 7, 'modernalized theme park ?? ', 'yes..More technical and modern one will be recommended ', 'answered', '2025-07-13 20:10:53', '2025-07-13 20:11:39', 1),
(24, 25, 20, 'suggestion to have a best parking facility', 'yeah go-ahead', 'answered', '2025-07-13 20:19:50', '2025-07-13 20:20:16', 1),
(25, 16, 14, 'how much is the sqft ', 'the office is 2500 sqft so have to manufacture accordingly ', 'answered', '2025-07-14 14:52:17', '2025-07-14 14:52:58', 1);

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
CREATE TABLE IF NOT EXISTS `user` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(25) NOT NULL,
  `company` varchar(50) NOT NULL,
  `email` varchar(25) NOT NULL,
  `contact_number` varchar(10) NOT NULL,
  `password` varchar(15) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `address` varchar(100) NOT NULL,
  `role` varchar(50) DEFAULT 'user',
  PRIMARY KEY (`user_id`,`email`)
) ENGINE=MyISAM AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`user_id`, `name`, `company`, `email`, `contact_number`, `password`, `address`, `role`) VALUES
(14, 'Renisha', 'TCS pvt ltd', 'renisha123@gmail.com', '12345687', 'renisha23', '#13, 5th cross , freezer town mosque road, , bengaluru karantaka 560005', 'user'),
(13, 'SahanaToufiq', 'tender Sphere', 'superadmin@gmail.com', '7982322252', 'superadmi', '#05, 4th cross B , MM layout shampur main road , bengaluru karantaka 560045', 'superadmin'),
(15, 'SAHANA ', 'TCS pvt ltd', 'sahana123@gmail.com', '12345687', 'sahana123', '#13, 5th cross , freezer town mosque road, , bengaluru karantaka 560005', 'user'),
(7, 'rafiqa', 'QBS constructors', 'rafiqa28@gmail.com', '1234567890', '09876', '#45, HBCS layout AMC main road bengaluru-45', 'user'),
(8, 'rahman', 'KPR enterprise and construction', 'rahman25@gmail.com', '1234567890', '123456', '#78, kanakapura layout shampura main road bengaluru-51', 'user'),
(9, 'suhail', 'wipro constructions', 'suhail12@gmail.com', '1234567890', '45678', '#17, MM layout AMC main road bengaluru-5', 'user'),
(10, 'Naziya', 'Accentures', 'naziya23@gmail.com', '7676278479', 'controlc', '#17, RT nagar  main road bengaluru-32', 'user'),
(16, 'Janani ', 'wipro pvt ltd', 'janani123@gmail.com', '7553397952', 'janani123', '#05, 4th cross B , MM layout shampur main road , bengaluru karantaka 560045', 'user'),
(18, 'Reni', 'wipro pvt ltd', 'mariarenisha16@gmail.com', '7783887952', 'renishareni', '#05, 4th cross B , MM layout shampur main road , bengaluru karantaka 560045', 'user'),
(19, 'rafi', 'QBS ', 'rafiqaafreen028@gmail.com', '7019669905', 'rafi28', '#05, 4th cross B , MM layout shampur main road , bengaluru karantaka 560045', 'user'),
(20, 'nisha', 'zoho', 'meghrunisha15@gmail.com', '9791592008', 'nisha1504', '32b rahmathnagar veeravanallur 627426', 'user');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
