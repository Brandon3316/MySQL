SELECT DISTINCT user.email, password, name, date_of_birth, kind, follower
FROM user, celebrity, follow
WHERE user.email = celebrity.email AND celebrity.kind = 'MovieStar' 
AND user.email IN (SELECT DISTINCT follower FROM follow)