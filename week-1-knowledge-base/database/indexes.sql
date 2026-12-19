
-- Note: PostgreSQL automatically indexes PRIMARY KEY and UNIQUE
-- columns, but does NOT automatically index FOREIGN KEY columns.

-- 1. Speeds up filtering and grouping documents by category_id
CREATE INDEX idx_documents_category_id
    ON documents (category_id);

-- 2. Speeds up joining and grouping documents by author_id
CREATE INDEX idx_documents_author_id
    ON documents (author_id);