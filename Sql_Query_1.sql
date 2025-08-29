SELECT hobby, AVG(TIMESTAMPDIFF(YEAR, date_of_birth, CURDATE())) AS average_age
FROM hobby, user
WHERE hobby.email = user.email
GROUP BY hobby