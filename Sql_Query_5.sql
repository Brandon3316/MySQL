SELECT user.name, user.email, COUNT(follower) AS follower_amount
FROM user, celebrity, follow
WHERE user.email = celebrity.email AND user.email = follow.followee 
GROUP BY user.name, user.email
HAVING follower_amount > 50
ORDER BY follower_amount ASC;
