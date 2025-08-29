SELECT id, email, COUNT(topicid) AS topic_amount
FROM vendor, vendor_topic, vendor_ambassador
WHERE vendor.id = vendor_ambassador.vendorid AND vendor_topic.vendorid = vendor_ambassador.vendorid 
GROUP BY id