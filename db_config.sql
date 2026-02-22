DROP USER IF EXISTS 'codealpha'@'localhost';

CREATE USER 'codealpha'@'localhost' IDENTIFIED BY 'alpha123';

GRANT ALL PRIVILEGES ON codealpha_security.* TO 'codealpha'@'localhost';

FLUSH PRIVILEGES;