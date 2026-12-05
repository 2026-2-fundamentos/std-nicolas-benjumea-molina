SELECT CAST(strftime('%Y', c14) AS INTEGER) AS year, COUNT(*) AS cant FROM tbl1 WHERE strftime('%Y', c14) = '2018' GROUP BY year;
