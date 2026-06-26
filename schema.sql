CREATE DATABASE IF NOT EXISTS expense_manager;
USE expense_manager;

DROP TABLE IF EXISTS `expenses`;

CREATE TABLE `expenses` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `expense_date` date NOT NULL,
  `amount` DECIMAL(10,2) NOT NULL,
  `category` varchar(255) NOT NULL,
  `notes` text,
  PRIMARY KEY (`id`)
);