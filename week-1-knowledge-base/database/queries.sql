-- 1. How many documents were created by each user (including users with 0 docs)?
SELECT
    u.id AS user_id,
    u.full_name,
    u.role,
    COUNT(d.id) AS total_documents,
    COALESCE(SUM(d.view_count), 0) AS total_views
FROM users u
LEFT JOIN documents d ON u.id = d.author_id
GROUP BY u.id, u.full_name, u.role
ORDER BY total_documents DESC, total_views DESC;


-- 2. How many documents belong to each category, and what is the average view count?
SELECT
    c.id AS category_id,
    c.name AS category_name,
    COUNT(d.id) AS total_documents,
    COALESCE(SUM(d.view_count), 0) AS total_views,
    ROUND(COALESCE(AVG(d.view_count), 0), 2) AS avg_views_per_doc
FROM categories c
LEFT JOIN documents d ON c.id = d.category_id
GROUP BY c.id, c.name
ORDER BY total_documents DESC, avg_views_per_doc DESC;


-- 3. How many documents are associated with each tag (most frequently used tags first)?
SELECT
    t.id AS tag_id,
    t.name AS tag_name,
    COUNT(dt.document_id) AS document_count
FROM tags t
LEFT JOIN document_tags dt ON t.id = dt.tag_id
GROUP BY t.id, t.name
ORDER BY document_count DESC, t.name ASC;


-- 4. Which users have created more than three documents? (GROUP BY ... HAVING)
SELECT
    u.id AS user_id,
    u.username,
    u.full_name,
    COUNT(d.id) AS document_count,
    SUM(d.view_count) AS total_views
FROM users u
INNER JOIN documents d ON u.id = d.author_id
GROUP BY u.id, u.username, u.full_name
HAVING COUNT(d.id) > 3
ORDER BY document_count DESC, total_views DESC;


-- 5. Which categories have more than two published documents, and how many views do they get?
SELECT
    c.name AS category_name,
    COUNT(d.id) AS published_docs,
    SUM(d.view_count) AS total_views,
    ROUND(AVG(d.view_count), 2) AS avg_views
FROM categories c
INNER JOIN documents d ON c.id = d.category_id
WHERE d.status = 'published'
GROUP BY c.id, c.name
HAVING COUNT(d.id) > 2
ORDER BY total_views DESC;