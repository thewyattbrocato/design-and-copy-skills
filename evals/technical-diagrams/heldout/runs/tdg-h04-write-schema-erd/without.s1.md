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
        uuid finding_id FK "optional/nullable"
        uuid inspection_id FK "required"
        text storage_key
    }

    sites ||..o{ inspections : "site_id -> sites.id"
    inspections ||..o{ findings : "inspection_id -> inspections.id"
    inspections ||..o{ photos : "inspection_id -> inspections.id"
    findings |o..o{ photos : "finding_id -> findings.id"
```

All four relationships use non-identifying (`..`) notation because every table has its own surrogate `id` primary key. `findings |o..o{ photos` captures that each finding has zero or many photos and each photo may belong to zero or one finding. No extra tables, columns, indexes, or triggers are included.
