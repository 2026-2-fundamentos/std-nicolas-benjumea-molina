SELECT CAST(strftime('%Y', c23) AS INTEGER) AS year, AVG(c21) FROM tbl2 GROUP BY year ORDER BY year;
