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
  inspections ||..o{ findings : "records"
  inspections ||..o{ photos : "includes"
  findings |o..o{ photos : "has"
```

- All four relationships use dotted non-identifying connectors (`..`) because each table has its own independent primary key (`id`).
- `photos` has a dual path: `inspection_id` is required (`||..o{` from `inspections`), while `finding_id` is optional/nullable (`|o..o{` from `findings`), so a photo may belong to no finding.
- Mermaid `erDiagram` does not natively link specific FK columns to their referenced PK columns, enforce column-level nullability, or model schema ownership, so the FK targets and required/nullable rules are recorded in the attribute comments above.
