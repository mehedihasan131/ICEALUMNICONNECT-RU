-- Add attachment column to events table for supporting event attachments (PDF/image)
-- Run this script if you have an existing events table without the attachment column
-- Example: mysql -u root -p alumniconnect < add_event_attachment_column.sql

USE alumniconnect;

ALTER TABLE events ADD COLUMN attachment VARCHAR(255) DEFAULT NULL;

-- Verify the column was added
SHOW COLUMNS FROM events LIKE 'attachment';
