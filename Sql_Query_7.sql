SELECT description, COUNT(DISTINCT email) AS users
FROM blurt_analysis, topic
WHERE topic.id = blurt_analysis.topicid
GROUP BY description