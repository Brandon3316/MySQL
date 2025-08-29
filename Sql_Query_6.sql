SELECT A.email as users_A, B.email AS users_B, A.hobby AS hobby_A, B.hobby AS hobby_B
FROM hobby A, hobby B, follow
WHERE A.hobby = B.hobby AND A.email != B.email 
AND follow.follower = A.email AND follow.followee = B.email