SELECT name, address
FROM celebrity, user
WHERE celebrity.email = user.email AND celebrity.kind != 'MovieStar'