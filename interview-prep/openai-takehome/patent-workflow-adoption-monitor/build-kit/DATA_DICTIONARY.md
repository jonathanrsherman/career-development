# Enterprise data dictionary

All supplied rows are synthetic. This dictionary is generated from the delivered SQL and SQLite fixture. Null is unavailable, not zero.

Use dataset_id to isolate datasets, parent foreign keys for bridges, and effective dated membership and assignment records. No actual employee names, patent numbers, confidential records or API credentials are present.

## applications

6000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| title | TEXT | Yes |  |
| complexity | TEXT | Yes |  |
| current_stage | TEXT | Yes |  |
| confidentiality | TEXT | Yes |  |

## assignments

6000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| application_id | TEXT | Yes | References applications.id |
| examiner_id | TEXT | Yes | References examiners.id |
| valid_from | TEXT | Yes |  |
| valid_to | TEXT | No |  |

## barriers

111 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| category | TEXT | Yes |  |
| opened_at | TEXT | Yes |  |
| resolved_at | TEXT | No |  |
| note | TEXT | Yes |  |

## datasets

1 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| synthetic | INTEGER | Yes |  |
| seed | INTEGER | Yes |  |
| start_date | TEXT | Yes |  |
| cutoff | TEXT | Yes |  |
| generator_version | TEXT | Yes |  |

## examiners

300 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| display_name | TEXT | Yes |  |
| experience_band | TEXT | Yes |  |
| eligible | INTEGER | Yes |  |
| invited_at | TEXT | No |  |
| champion | INTEGER | Yes |  |

## feedback

300 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| invited_at | TEXT | Yes |  |
| responded_at | TEXT | No |  |
| clarity_rating | INTEGER | No |  |
| usefulness_rating | INTEGER | No |  |
| note | TEXT | No |  |

## finding_evidence

12000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| finding_id | TEXT | Yes | Primary key |
| record_id | TEXT | Yes | Primary key |
| relationship | TEXT | Yes |  |

## findings

6000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| application_id | TEXT | Yes | References applications.id |
| snapshot_id | TEXT | Yes | References snapshots.id |
| category | TEXT | Yes |  |
| severity | TEXT | Yes |  |
| opened_at | TEXT | Yes |  |
| due_at | TEXT | No |  |

## governance_decisions

3 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| gate_day | INTEGER | Yes |  |
| owner_role | TEXT | Yes |  |
| status | TEXT | Yes |  |
| decision_at | TEXT | Yes |  |
| evidence_refs | TEXT | Yes |  |
| conditions | TEXT | Yes |  |

## incidents

3 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| severity | TEXT | Yes |  |
| confirmed | INTEGER | Yes |  |
| unauthorized_disclosure | INTEGER | Yes |  |
| detected_at | TEXT | Yes |  |
| contained_at | TEXT | No |  |
| source_coverage_known | INTEGER | Yes |  |
| description | TEXT | Yes |  |

## licenses

272 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| assigned_at | TEXT | Yes |  |
| revoked_at | TEXT | No |  |
| enabled | INTEGER | Yes |  |

## measurements

3764 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| pair_id | TEXT | Yes |  |
| application_id | TEXT | Yes | References applications.id |
| run_id | TEXT | No | References runs.id |
| phase | TEXT | Yes |  |
| scope | TEXT | Yes |  |
| effort_minutes | REAL | No |  |
| manual_minutes | REAL | No |  |
| token_count | INTEGER | No |  |
| step_count | INTEGER | No |  |
| execution_seconds | REAL | No |  |
| automated_steps | INTEGER | No |  |
| method | TEXT | Yes |  |
| recorded_at | TEXT | Yes |  |

## memberships

300 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| unit_id | TEXT | Yes | References org_units.id |
| valid_from | TEXT | Yes |  |
| valid_to | TEXT | No |  |

## opportunities

25800 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| day | TEXT | Yes |  |
| task_count | INTEGER | Yes |  |
| coverage_known | INTEGER | Yes |  |

## org_units

15 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| parent_id | TEXT | No | References org_units.id |
| name | TEXT | Yes |  |
| kind | TEXT | Yes |  |

## quality_reviews

477 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| run_id | TEXT | Yes | References runs.id |
| reviewed_at | TEXT | Yes |  |
| sampled_claims | INTEGER | Yes |  |
| supported_claims | INTEGER | Yes |  |
| missed_critical_issues | INTEGER | Yes |  |
| method | TEXT | Yes |  |

## runs

2744 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| application_id | TEXT | Yes | References applications.id |
| examiner_id | TEXT | Yes | References examiners.id |
| snapshot_id | TEXT | Yes | References snapshots.id |
| started_at | TEXT | Yes |  |
| completed_at | TEXT | No |  |
| effort_minutes | REAL | No |  |

## snapshot_members

12000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| snapshot_id | TEXT | Yes | Primary key |
| record_id | TEXT | Yes | Primary key |

## snapshots

6000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| application_id | TEXT | Yes | References applications.id |
| cutoff | TEXT | Yes |  |
| pack_version | INTEGER | Yes |  |

## source_records

12000 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| application_id | TEXT | Yes | References applications.id |
| version | INTEGER | Yes |  |
| created_at | TEXT | Yes |  |
| record_ref | TEXT | Yes |  |
| body | TEXT | Yes |  |
| sha256 | TEXT | Yes |  |

## tool_calls

2744 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| run_id | TEXT | Yes | References runs.id |
| occurred_at | TEXT | Yes |  |
| model_version | TEXT | Yes |  |
| input_tokens | INTEGER | No |  |
| cached_input_tokens | INTEGER | No |  |
| output_tokens | INTEGER | No |  |
| cost_usd | REAL | No |  |
| cost_basis | TEXT | Yes |  |
| retry_count | INTEGER | Yes |  |
| latency_ms | INTEGER | Yes |  |
| stop_reason | TEXT | No |  |

## training

297 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| dataset_id | TEXT | Yes | References datasets.id |
| examiner_id | TEXT | Yes | References examiners.id |
| activity_type | TEXT | Yes |  |
| occurred_at | TEXT | Yes |  |
| assessed | INTEGER | Yes |  |
| passed | INTEGER | No |  |
| version | TEXT | Yes |  |

## workflow_events

10340 fixture rows

| Column | SQL type | Required | Key |
| --- | --- | --- | --- |
| id | TEXT | Yes | Primary key |
| schema_version | INTEGER | Yes |  |
| synthetic | INTEGER | Yes |  |
| actor_id | TEXT | Yes |  |
| dataset_id | TEXT | Yes | References datasets.id |
| request_id | TEXT | Yes |  |
| examiner_id | TEXT | Yes | References examiners.id |
| application_id | TEXT | Yes | References applications.id |
| run_id | TEXT | No | References runs.id |
| finding_id | TEXT | No | References findings.id |
| event_type | TEXT | Yes |  |
| occurred_at | TEXT | Yes |  |
| recorded_at | TEXT | Yes |  |
| source_system | TEXT | Yes |  |
| provenance | TEXT | Yes |  |
| payload | TEXT | Yes |  |
