CREATE DATABASE slot_booking;

USE slot_booking;

CREATE TABLE slots (
    id INT AUTO_INCREMENT PRIMARY KEY,
    slot_time VARCHAR(50),
    status VARCHAR(20) DEFAULT 'available',
    user_name VARCHAR(50)
);

INSERT INTO slots (slot_time) VALUES
('9:00 AM'),
('10:00 AM'),
('11:00 AM'),
('12:00 PM'),
('1:00 PM'),
('2:00 PM');

select * from slots;