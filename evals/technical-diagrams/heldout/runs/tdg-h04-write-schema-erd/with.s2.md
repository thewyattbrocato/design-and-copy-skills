```mermaid
erDiagram
    accTitle: Field-inspection database ERD
    accDescr: Four tables connected by non-identifying foreign keys where photos must reference an inspection and may optionally reference a finding.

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
        uuid finding_id FK "nullable, references findings.id"
        uuid inspection_id FK "required, references inspections.id"
        text storage_key
    }

    sites ||..o{ inspections : "has"
    inspections ||..o{ findings : "records"
    inspections ||..o{ photos : "has"
    findings |o..o{ photos : "has (optional FK)"
```

- **Dual path on `photos`:** Every photo requires an `inspection_id` referencing `inspections.id`; `finding_id` is nullable (`|o..o{`), so a photo may belong to zero findings.
- **Line style:** Dotted lines (`..`) mark non-identifying relationships because each child table has its own `id` primary key.
- **Notation limit:** Mermaid `erDiagram` does not visually bind or enforce individual FK columns to their referenced PK column, so those mappings appear in the attribute comments (`required, references ...` / `nullable, references ...`).
