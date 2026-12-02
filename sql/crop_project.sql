-- ER-to-Relational Transformation
-- FAOSTAT crops database (Brazil, India, China, USA; maize, rice, soybeans, wheat; 2018-2024)

-- Rerun safety: drop children first, then parents
DROP TABLE IF EXISTS observation, data_source, element, crop, country CASCADE;

-- Table 1: COUNTRY
CREATE TABLE country (
    country_id     INTEGER PRIMARY KEY,
    country_name   VARCHAR(100) NOT NULL,
    area_code_m49  VARCHAR(10)  NOT NULL UNIQUE
);

-- Table 2: CROP
CREATE TABLE crop (
    crop_id        INTEGER PRIMARY KEY,
    crop_name      VARCHAR(100) NOT NULL,
    item_code_cpc  VARCHAR(20)  NOT NULL UNIQUE
);

-- Table 3: ELEMENT
CREATE TABLE element (
    element_id     INTEGER PRIMARY KEY,
    element_code   VARCHAR(20)  NOT NULL UNIQUE,
    element_name   VARCHAR(100) NOT NULL
);

-- Table 4: DATA_SOURCE
CREATE TABLE data_source (
    source_id    INTEGER PRIMARY KEY,
    source_name  VARCHAR(150) NOT NULL,
    source_url   TEXT,
    domain_code  VARCHAR(10),
    domain_name  VARCHAR(150)
);

-- Table 5: OBSERVATION
CREATE TABLE observation (
    observation_id    INTEGER PRIMARY KEY,
    country_id        INTEGER NOT NULL REFERENCES country(country_id),
    crop_id           INTEGER NOT NULL REFERENCES crop(crop_id),
    element_id        INTEGER NOT NULL REFERENCES element(element_id),
    source_id         INTEGER NOT NULL REFERENCES data_source(source_id),
    year              SMALLINT NOT NULL CHECK (year BETWEEN 2018 AND 2024),
    value             NUMERIC(18,2) CHECK (value >= 0),
    unit              VARCHAR(20),
    flag              VARCHAR(5),
    flag_description  VARCHAR(100),
    note              TEXT,
    UNIQUE (country_id, crop_id, element_id, year)
);