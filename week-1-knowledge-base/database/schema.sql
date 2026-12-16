-- ============================================================
-- Knowledge Base / Support Docs API - Database Schema (3NF)
-- ============================================================

-- Users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'author',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_users_username_len CHECK (LENGTH(TRIM(username)) >= 3),
    CONSTRAINT chk_users_email_format CHECK (email LIKE '%@%.%'),
    CONSTRAINT chk_users_full_name_not_empty CHECK (LENGTH(TRIM(full_name)) > 0),
    CONSTRAINT chk_users_role CHECK (role IN ('admin', 'editor', 'author', 'viewer'))
);

-- Categories table
CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_categories_name_not_empty CHECK (LENGTH(TRIM(name)) > 0),
    CONSTRAINT chk_categories_slug_not_empty CHECK (LENGTH(TRIM(slug)) > 0)
);

-- Tags table
CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    slug VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_tags_name_not_empty CHECK (LENGTH(TRIM(name)) > 0),
    CONSTRAINT chk_tags_slug_not_empty CHECK (LENGTH(TRIM(slug)) > 0)
);

-- Documents table
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    slug VARCHAR(220) NOT NULL UNIQUE,
    content TEXT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'draft',
    is_pinned BOOLEAN NOT NULL DEFAULT FALSE,
    view_count INTEGER NOT NULL DEFAULT 0,
    author_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_documents_author
        FOREIGN KEY (author_id) REFERENCES users(id) ON DELETE RESTRICT,
    CONSTRAINT fk_documents_category
        FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT,
    CONSTRAINT chk_documents_title_not_empty CHECK (LENGTH(TRIM(title)) > 0),
    CONSTRAINT chk_documents_content_not_empty CHECK (LENGTH(TRIM(content)) > 0),
    CONSTRAINT chk_documents_status CHECK (status IN ('draft', 'published', 'archived')),
    CONSTRAINT chk_documents_view_count CHECK (view_count >= 0),
    CONSTRAINT chk_documents_timestamps CHECK (updated_at >= created_at)
);


CREATE TABLE document_tags (
    document_id INTEGER NOT NULL,
    tag_id INTEGER NOT NULL,
    assigned_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (document_id, tag_id),

    CONSTRAINT fk_document_tags_document
        FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE,
    CONSTRAINT fk_document_tags_tag
        FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
);



CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    slug VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_categories_name_not_empty CHECK (LENGTH(TRIM(name)) > 0),
    CONSTRAINT chk_categories_slug_not_empty CHECK (LENGTH(TRIM(slug)) > 0)
);


CREATE TABLE tags (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    slug VARCHAR(50) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_tags_name_not_empty CHECK (LENGTH(TRIM(name)) > 0),
    CONSTRAINT chk_tags_slug_not_empty CHECK (LENGTH(TRIM(slug)) > 0)
);