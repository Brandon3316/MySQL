SELECT name, COUNT(topicid) AS topic_list
FROM vendor, vendor_topic
WHERE vendor.id = vendor_topic.vendorid
GROUP BY name
ORDER BY topic_list DESC