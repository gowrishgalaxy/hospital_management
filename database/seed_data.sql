-- Seed Data for MediTrack
-- Theme: Government Hospital Mysuru
-- Demo password for every seeded user: user@123
--
-- Run this after database_schema.sql on a fresh database.
-- Staff and patient names are realistic demo data, not real personal records.

INSERT INTO users (id, email, password_hash, role, is_active) VALUES
(1, 'admin@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'admin', TRUE),
(2, 'staff@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(3, 'dr.shanthi@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(4, 'dr.asha@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(5, 'dr.manjunath@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(6, 'dr.bhavya@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(7, 'dr.purushotham@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(8, 'dr.murali@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(9, 'dr.lakshmi@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(10, 'nurse.nandini@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(11, 'lab.lokesh@hospital.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'staff', TRUE),
(12, 'patient@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'patient', TRUE),
(13, 'yogesh@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'patient', TRUE),
(14, 'surya@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'patient', TRUE),
(15, 'krupa@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'patient', TRUE),
(16, 'chiru@example.com', 'scrypt:32768:8:1$xuDKqcgFzBrH6elN$4bb6b88fe173201bcde8cd118b72682b8a51f8e929729fed572367bf51e57f234a4dfd746cea6aafd6e83a980c8a7c4a86e9bca4a890c767e0577c5957582edf', 'patient', TRUE);

INSERT INTO departments (id, name, description, is_active) VALUES
(1, 'General Medicine', 'Adult outpatient care, fever clinic, chronic disease follow-up, and ward admissions.', TRUE),
(2, 'Paediatrics', 'Child health services, immunisation review, nutrition counselling, and paediatric OPD.', TRUE),
(3, 'Orthopaedics', 'Fracture care, joint pain evaluation, trauma follow-up, and rehabilitation referrals.', TRUE),
(4, 'Dental', 'Dental OPD services, oral health screening, tooth pain evaluation, and minor dental procedures.', TRUE),
(5, 'Dermatology', 'Skin, hair, and allergy consultations with outpatient dermatology follow-up.', TRUE),
(6, 'Obstetrics and Gynaecology', 'Antenatal care, maternity services, gynaecology OPD, and women''s health support.', TRUE),
(7, 'Emergency and Diagnostics', 'Emergency triage, casualty support, sample collection, and routine diagnostics.', TRUE);

INSERT INTO hospitals (id, name, address, phone, is_active) VALUES
(1, 'Government Hospital Mysuru', 'Irwin Road, next to Railway Station, Mysuru, Karnataka 570001', '0821-2520512', TRUE);

-- Staff users 2-11 map one-to-one to staff rows 1-10.
INSERT INTO staff (id, user_id, hospital_id, department_id, name, designation, staff_type, is_active) VALUES
(1, 2, 1, 1, 'Dr. Sangeetha', 'Senior Physician', 'doctor', TRUE),
(2, 3, 1, 5, 'Dr. Shanthi', 'Dermatologist', 'doctor', TRUE),
(3, 4, 1, 1, 'Dr. Asha', 'OPD Doctor', 'doctor', TRUE),
(4, 5, 1, 3, 'Dr. Manjunath', 'Orthopaedic Surgeon', 'doctor', TRUE),
(5, 6, 1, 4, 'Dr. Bhavya', 'Dental Surgeon', 'doctor', TRUE),
(6, 7, 1, 2, 'Dr. Purushotham', 'Paediatrician', 'doctor', TRUE),
(7, 8, 1, 7, 'Dr. Murali', 'Emergency Physician', 'doctor', TRUE),
(8, 9, 1, 6, 'Dr. Lakshmi', 'Gynaecology', 'doctor', TRUE),
(9, 10, 1, 7, 'Nandini C.', 'Staff Nurse', 'nurse', TRUE),
(10, 11, 1, 7, 'Lokesh M.', 'Lab Technician', 'lab_technician', TRUE);

-- Patient users 12-16 map one-to-one to patient rows 1-5.
INSERT INTO patients (id, user_id, name, phone, date_of_birth, address) VALUES
(1, 12, 'Ananya', '9876543201', '2000-01-01', 'No. 14, Vani Vilas Road, Lakshmipuram, Mysuru'),
(2, 13, 'Yogesh H M', '9876543202', '2005-08-15', '447, KRS Road, Hootagalli, Mysuru'),
(3, 14, 'Surya', '9876543203', '2009-09-29', '4th Cross, Kaveri Badavane, Mysuru'),
(4, 15, 'Krupa', '9876543204', '2010-01-17', '5th Cross, KHB colony, Mysuru'),
(5, 16, 'Chiranth P', '9876543205', '2015-03-21', '4th stage, Vijaynagara, Mysuru');

INSERT INTO appointments (id, patient_id, staff_id, hospital_id, appointment_date, status, notes) VALUES
(1, 1, 1, 1, '2026-05-20 10:30:00', 'scheduled', 'General medicine OPD review for fever and fatigue.'),
(2, 2, 2, 1, '2026-05-21 14:00:00', 'scheduled', 'Derma follow-up for recurring skin rash.'),
(3, 2, 4, 1, '2026-05-21 14:00:00', 'scheduled', 'Orthopaedic review after ankle sprain.'),
(4, 3, 2, 1, '2026-05-21 14:00:00', 'scheduled', 'Derma follow-up for recurring skin rash.'),
(5, 4, 5, 1, '2026-05-22 09:15:00', 'scheduled', 'Dental consultation for tooth pain and oral screening.'),
(6, 5, 6, 1, '2026-05-17 15:30:00', 'cancelled', 'Paediatric review appointment cancelled by patient family.');

INSERT INTO health_records (id, patient_id, staff_id, visit_date, diagnosis, prescription, notes) VALUES
(1, 1, 1, '2026-05-10', 'Viral fever with mild dehydration', 'Paracetamol 500mg as needed, ORS, rest, follow-up if fever persists.', 'Vitals stable; advised hydration and return precautions.'),
(2, 2, 2, '2026-05-11', 'Allergic dermatitis', 'Cetirizine at night for 5 days and calamine lotion twice daily.', 'Avoid suspected soap trigger; review after one week.'),
(3, 4, 3, '2026-05-12', 'Dental caries with gum irritation', 'Chlorhexidine mouth rinse and dental filling appointment advised.', 'Oral hygiene counselling completed.'),
(4, 2, 4, '2026-05-13', 'Left ankle sprain', 'Crepe bandage, ice compression, and ibuprofen after food for 3 days.', 'No fracture signs; physiotherapy if pain persists.'),
(5, 5, 6, '2026-05-14', 'Upper respiratory tract infection', 'Steam inhalation, saline drops, and cetirizine syrup at night for 3 days.', 'No respiratory distress observed.');

INSERT INTO record_attachments (id, health_record_id, original_filename, stored_filename, content_type) VALUES
(1, 1, 'government-hospital-mysuru-record-01.pdf', 'sample-ghm-record-01.pdf', 'application/pdf'),
(2, 2, 'government-hospital-mysuru-record-02.pdf', 'sample-ghm-record-02.pdf', 'application/pdf'),
(3, 3, 'government-hospital-mysuru-record-03.pdf', 'sample-ghm-record-03.pdf', 'application/pdf'),
(4, 4, 'government-hospital-mysuru-record-04.pdf', 'sample-ghm-record-04.pdf', 'application/pdf'),
(5, 5, 'government-hospital-mysuru-record-05.pdf', 'sample-ghm-record-05.pdf', 'application/pdf');
