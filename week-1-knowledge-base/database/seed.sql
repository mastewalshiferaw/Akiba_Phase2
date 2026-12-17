INSERT INTO users (username, email, full_name, role, is_active) VALUES
('abebe_k', 'abebe.kebede@akibadocs.dev', 'Abebe Kebede', 'admin', TRUE),
('sara_t',  'sara.tadesse@akibadocs.dev', 'Sara Tadesse', 'editor', TRUE),
('dawit_m', 'dawit.mekonnen@akibadocs.dev', 'Dawit Mekonnen', 'author', TRUE),
('hana_g',  'hana.girma@akibadocs.dev', 'Hana Girma', 'author', TRUE),
('yonas_b', 'yonas.bekele@akibadocs.dev', 'Yonas Bekele', 'author', TRUE),
('liya_a',  'liya.alemayehu@akibadocs.dev', 'Liya Alemayehu', 'viewer', TRUE);


INSERT INTO categories (name, slug, description) VALUES
('Python Programming', 'python-programming', 'Core Python syntax, virtual environments, async, and clean coding practices.'),
('Django Development', 'django-development', 'Building web backends and REST APIs with Django and Django REST Framework.'),
('PostgreSQL', 'postgresql', 'Relational database design, SQL queries, indexing, and administration.'),
('API Development', 'api-development', 'REST conventions, status codes, pagination, filtering, and API versioning.'),
('Authentication & Security', 'authentication-security', 'JWT, session management, password hashing, and role-based access control.'),
('Testing & Software Engineering', 'testing-software-engineering', 'Unit testing, integration testing, Git workflows, and software engineering principles.');

INSERT INTO tags (name, slug) VALUES
('Python', 'python'),
('Django', 'django'),
('PostgreSQL', 'postgresql'),
('SQL', 'sql'),
('REST API', 'rest-api'),
('Authentication', 'authentication'),
('JWT', 'jwt'),
('Testing', 'testing'),
('Pytest', 'pytest'),
('Database Design', 'database-design'),
('Indexing', 'indexing'),
('Best Practices', 'best-practices');


INSERT INTO documents (title, slug, content, status, is_pinned, view_count, author_id, category_id) VALUES
('Setting Up Python Virtual Environments', 'setting-up-python-virtual-environments',
 'Learn how to isolate project dependencies using python -m venv venv, activate environments across Windows and Unix, and freeze requirements.txt.',
 'published', TRUE, 420, 1, 1),

('Python Decorators and Generators Explained', 'python-decorators-and-generators-explained',
 'Understand how higher-order functions enable decorators for logging and auth, and how generators stream large datasets without high memory usage.',
 'published', FALSE, 285, 1, 1),

('Asynchronous Programming with Python asyncio', 'asynchronous-programming-with-python-asyncio',
 'An introduction to event loops, async/await syntax, and concurrent I/O operations for high-throughput Python services.',
 'published', FALSE, 190, 2, 1),

('Writing Safer Code with Python Type Hints', 'writing-safer-code-with-python-type-hints',
 'Use typing annotations, dataclasses, and static type checkers like mypy to catch bugs before runtime.',
 'draft', FALSE, 45, 3, 1),

('Structuring a Scalable Django Project', 'structuring-a-scalable-django-project',
 'Best practices for organizing Django apps, splitting settings for development and production, and managing environment variables safely.',
 'published', TRUE, 510, 4, 2),

('Mastering the Django ORM and QuerySets', 'mastering-the-django-orm-and-querysets',
 'Avoid N+1 query problems using select_related and prefetch_related while writing clean, readable database queries in Django.',
 'published', FALSE, 375, 5, 2),

('Handling Database Migrations Safely in Django', 'handling-database-migrations-safely-in-django',
 'How makemigrations and migrate work under the hood, plus strategies for zero-downtime schema changes.',
 'published', FALSE, 230, 1, 2),

('Building Serializers in Django REST Framework', 'building-serializers-in-django-rest-framework',
 'Validate incoming JSON payloads and shape nested API responses using ModelSerializer and custom field validators.',
 'published', FALSE, 340, 2, 2),

('Designing Relational Databases in Third Normal Form', 'designing-relational-databases-in-third-normal-form',
 'Eliminate duplicate data and update anomalies by applying 1NF, 2NF, and 3NF when modeling entities and relationships.',
 'published', TRUE, 615, 2, 3),

('PostgreSQL JOINs: INNER, LEFT, and Aggregation', 'postgresql-joins-inner-left-and-aggregation',
 'Combine normalized tables using INNER JOIN and LEFT JOIN, and summarize metrics with COUNT, SUM, GROUP BY, and HAVING.',
 'published', FALSE, 480, 3, 3),

('Query Optimization with PostgreSQL Indexes and EXPLAIN', 'query-optimization-with-postgresql-indexes-and-explain',
 'Read PostgreSQL execution plans using EXPLAIN and EXPLAIN ANALYZE to replace slow Sequential Scans with fast Index Scans.',
 'published', TRUE, 530, 3, 3),

('Enforcing Data Integrity with PostgreSQL Constraints', 'enforcing-data-integrity-with-postgresql-constraints',
 'Use PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, and CHECK constraints so invalid data can never enter your tables.',
 'published', FALSE, 295, 4, 3),

('PostgreSQL Backup and Restore with pg_dump', 'postgresql-backup-and-restore-with-pg-dump',
 'Create automated logical backups with pg_dump and restore databases reliably with pg_restore or psql.',
 'archived', FALSE, 120, 1, 3),

('RESTful API Design Conventions and Naming', 'restful-api-design-conventions-and-naming',
 'Design predictable resource URLs using nouns, plural collections, and proper HTTP methods (GET, POST, PUT, PATCH, DELETE).',
 'published', FALSE, 410, 1, 4),

('Implementing API Pagination, Filtering, and Sorting', 'implementing-api-pagination-filtering-and-sorting',
 'Keep API responses fast by paginating large lists with limit/offset or cursor pagination and indexing filter columns.',
 'published', FALSE, 305, 2, 4),

('Standardizing HTTP Status Codes and Error Responses', 'standardizing-http-status-codes-and-error-responses',
 'Return consistent JSON error structures and accurate HTTP status codes such as 400, 401, 403, 404, 409, and 500.',
 'draft', FALSE, 60, 3, 4),

('Understanding JWT Authentication Flow', 'understanding-jwt-authentication-flow',
 'How JSON Web Tokens work with access and refresh tokens, signature verification, expiration, and stateless API auth.',
 'published', TRUE, 590, 4, 5),

('Secure Password Hashing with Argon2 and PBKDF2', 'secure-password-hashing-with-argon2-and-pbkdf2',
 'Never store plain-text passwords. Learn why salting and slow key-derivation functions protect user credentials.',
 'published', FALSE, 260, 5, 5),

('Implementing Role-Based Access Control in APIs', 'implementing-role-based-access-control-in-apis',
 'Restrict endpoints by user roles such as admin, editor, author, and viewer using clean permission classes.',
 'published', FALSE, 315, 1, 5),

('Getting Started with Unit Testing in Pytest', 'getting-started-with-unit-testing-in-pytest',
 'Write fast, isolated unit tests using pytest fixtures, parametrize, and clear assertions.',
 'published', FALSE, 360, 2, 6),

('Integration Testing APIs Against a Real PostgreSQL Database', 'integration-testing-apis-against-a-real-postgresql-database',
 'Test full request-to-database flows using isolated test databases and transaction rollbacks.',
 'published', FALSE, 275, 3, 6),

('Clean Code and Git Pull Request Workflows', 'clean-code-and-git-pull-request-workflows',
 'Collaborate effectively with feature branches, meaningful commit messages, code reviews, and thorough README documentation.',
 'published', FALSE, 445, 4, 6);


INSERT INTO document_tags (document_id, tag_id) VALUES
(1, 1), (1, 12),
(2, 1), (2, 12),
(3, 1), (3, 5),
(4, 1), (4, 8), (4, 12),
(5, 1), (5, 2), (5, 12),
(6, 2), (6, 3), (6, 4),
(7, 2), (7, 10),
(8, 1), (8, 2), (8, 5),
(9, 3), (9, 4), (9, 10),
(10, 3), (10, 4),
(11, 3), (11, 4), (11, 11),
(12, 3), (12, 4), (12, 10),
(13, 3), (13, 12),
(14, 5), (14, 12),
(15, 2), (15, 5), (15, 11),
(16, 5), (16, 12),
(17, 5), (17, 6), (17, 7),
(18, 1), (18, 6), (18, 12),
(19, 2), (19, 6), (19, 7),
(20, 1), (20, 8), (20, 9),
(21, 3), (21, 5), (21, 8), (21, 9),
(22, 8), (22, 12);