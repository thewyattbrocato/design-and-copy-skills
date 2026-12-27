```mermaid
erDiagram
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

    sites ||..o{ inspections : "has"
    inspections ||..o{ findings : "has"
    inspections ||..o{ photos : "has"
    findings |o..o{ photos : "has"
```

- Dashed connectors (`..`) indicate non-identifying relationships because each table has its own `id` primary key.
- `|o..o{` on `findings` → `photos` captures that a finding has zero or many photos and `finding_id` is nullable (a photo may belong to no finding).
- `||..o{` on the remaining three relationships captures that the parent foreign key is required (`NOT NULL`) while the child side is zero or many.
