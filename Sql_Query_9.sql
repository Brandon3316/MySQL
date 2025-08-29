SELECT name, COUNT(DISTINCT email) AS total_users
FROM vendor, advertisement, user_ad
WHERE vendor.id = advertisement.vendorid AND advertisement.id = user_ad.adid
GROUP BY name
