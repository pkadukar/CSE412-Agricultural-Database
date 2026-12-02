-- INSERT QUERIES

-- Insert a new country
INSERT INTO country (country_id, country_name, area_code_m49)
VALUES (5, 'Argentina', '032');

-- Insert a new crop
INSERT INTO crop (crop_id, crop_name, item_code_cpc)
VALUES (5, 'Barley', '0115');

-- Insert an observation: Argentina soybean production, 2023 (illustrative value)
INSERT INTO observation (observation_id, country_id, crop_id, element_id, source_id,
                         year, value, unit, flag, flag_description, note)
VALUES ((SELECT COALESCE(MAX(observation_id), 0) + 1 FROM observation),
        5, 3, 3, 1, 2023, 25000000.00, 't', NULL, NULL, 'test row');

-- UPDATE QUERIES

-- Flag the newest year as estimated
UPDATE observation
SET flag = 'E', flag_description = 'Estimated value'
WHERE year = 2024 AND source_id = 1;

-- Rename a country record
UPDATE country
SET country_name = 'Argentine Republic'
WHERE country_id = 5;

-- Correct the test production value
UPDATE observation
SET value = 46400000.00, note = 'Corrected test value'
WHERE country_id = 5 AND crop_id = 3 AND element_id = 3 AND year = 2023;

-- DELETE QUERIES

-- Remove the test observation
DELETE FROM observation
WHERE country_id = 5 AND crop_id = 3 AND element_id = 3 AND year = 2023;

-- Remove the test country
DELETE FROM country WHERE country_id = 5;

-- Remove the test crop
DELETE FROM crop WHERE crop_id = 5;

-- SELECT QUERIES

-- Combined production of the four countries per crop and year
SELECT o.year, k.crop_name, SUM(o.value) AS total_production_t
FROM observation o
JOIN crop k ON k.crop_id = o.crop_id
JOIN element e ON e.element_id = o.element_id
WHERE e.element_name = 'Production'
GROUP BY o.year, k.crop_name
ORDER BY k.crop_name, o.year;

-- Rank the countries by production for each crop in 2024
SELECT k.crop_name, c.country_name, o.value AS production_t,
       RANK() OVER (PARTITION BY k.crop_name ORDER BY o.value DESC) AS rank_in_crop
FROM observation o
JOIN country c ON c.country_id = o.country_id
JOIN crop k ON k.crop_id = o.crop_id
JOIN element e ON e.element_id = o.element_id
WHERE e.element_name = 'Production' AND o.year = 2024
ORDER BY k.crop_name, rank_in_crop;

-- Which country had the largest rice yield in 2024
SELECT c.country_name, o.value AS yield_kg_ha
FROM observation o
JOIN country c ON c.country_id = o.country_id
JOIN crop k ON k.crop_id = o.crop_id
JOIN element e ON e.element_id = o.element_id
WHERE k.crop_name = 'Rice' AND e.element_name = 'Yield' AND o.year = 2024
ORDER BY o.value DESC
LIMIT 1;
