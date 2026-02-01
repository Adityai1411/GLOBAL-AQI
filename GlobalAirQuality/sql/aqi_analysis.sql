SELECT 
    aqi_category,
    COUNT(*) AS location_count
FROM clean_aqi
GROUP BY aqi_category
ORDER BY location_count DESC;

SELECT
    CASE
        WHEN latitude > 40 THEN 'High Latitude'
        WHEN latitude BETWEEN 0 AND 40 THEN 'Mid Latitude'
        ELSE 'Low Latitude'
    END AS region,
    ROUND(AVG(aqi), 2) AS avg_aqi
FROM clean_aqi
GROUP BY region;

SELECT 
    latitude,
    longitude,
    aqi
FROM clean_aqi
ORDER BY aqi DESC
LIMIT 10;


SELECT
    ROUND(AVG(pm25),2) AS avg_pm25,
    ROUND(AVG(no2),2) AS avg_no2,
    ROUND(AVG(o3),2) AS avg_o3,
    ROUND(AVG(co),2) AS avg_co
FROM clean_aqi;
