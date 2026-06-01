-- Creates dedicated user and database for Airflow metadata.
-- Metabase uses the postgres superuser and manages its own schema.

CREATE USER airflow WITH PASSWORD 'airflow';
CREATE DATABASE airflow OWNER airflow;

CREATE DATABASE metabase;
