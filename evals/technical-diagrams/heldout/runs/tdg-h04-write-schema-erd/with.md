```mermaid
erDiagram
    sites ||..o{ inspections : "has"
    inspections ||..o{ findings : "has"
    inspections ||..o{ photos : "has"
    findings |o..o{ photos : "has"

    sites {
        uuid id PK
        text code UK
        text region
    }

    inspections {
        uuid id PK
        uuid site_id FK "required, references sites.id"
        timestamptz inspected_at
        text status
    }

    findings {
        uuid id PK
        uuid inspection_id FK "required, references inspections.id"
        text severity
        text summary
    }

    photos {
        uuid id PK
        uuid finding_id FK "optional/nullable, references findings.id"
        uuid inspection_id FK "required, references inspections.id"
        text storage_key
    }
```

- **Dual path & nullability:** Every `photos` row requires `inspection_id` (`inspections.id`), while `finding_id` (`findings.id`) is optional/nullable (`|o..o{`), so a photo may belong to no finding. Dashed (`..`) lines indicate non-identifying relationships because each table has its own `id` primary key.
- **Notation limit:** Mermaid `erDiagram` does not visually bind individual FK columns to their referenced PK columns or enforce uniqueness, nullability, or foreign-key constraints natively, so those mappings are recorded in the column comments.
