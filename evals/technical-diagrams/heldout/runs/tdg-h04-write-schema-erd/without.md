```mermaid
erDiagram
    sites {
        uuid id PK
        text code UK
        text region
    }

    inspections {
        uuid id PK
        uuid site_id FK "required"
        timestamptz inspected_at
        text status
    }

    findings {
        uuid id PK
        uuid inspection_id FK "required"
        text severity
        text summary
    }

    photos {
        uuid id PK
        uuid finding_id FK "nullable"
        uuid inspection_id FK "required"
        text storage_key
    }

    sites ||..o{ inspections : "has"
    inspections ||..o{ findings : "has"
    inspections ||..o{ photos : "has"
    findings |o..o{ photos : "has"
```

- `||` = exactly one, `|o` = zero or one (reflecting nullable `photos.finding_id`), `o{` = zero or many, and `..` = non-identifying relationship (each table uses its own `id` PK).
