-- Parameters are dataset, start and end; never substitute string concatenation.
-- Paired median uses individual comparable task differences, including negatives.
WITH paired AS (
 SELECT b.pair_id,b.effort_minutes-w.effort_minutes AS difference
 FROM measurements b JOIN measurements w
 ON b.dataset_id=w.dataset_id AND b.pair_id=w.pair_id
 AND b.application_id=w.application_id AND b.scope=w.scope
 WHERE b.dataset_id=:dataset AND b.phase='baseline' AND w.phase='workflow'
 AND w.recorded_at>=:start AND w.recorded_at<:end
 AND b.effort_minutes IS NOT NULL AND w.effort_minutes IS NOT NULL
), ordered AS (
 SELECT difference,ROW_NUMBER() OVER(ORDER BY difference) AS rn,COUNT(*) OVER() AS n FROM paired
)
SELECT AVG(difference) AS median_paired_minutes,(SELECT COUNT(*) FROM paired) AS sample_n
FROM ordered WHERE rn IN ((n+1)/2,(n+2)/2);

-- Weekly meaningful use with opportunity coverage and active seats at window end.
-- Use ISO UTC parameter timestamps; report the chosen local week boundaries explicitly.
WITH eligible AS (
 SELECT DISTINCT e.id FROM examiners e JOIN licenses l ON l.examiner_id=e.id AND l.dataset_id=e.dataset_id
 JOIN opportunities o ON o.examiner_id=e.id AND o.dataset_id=e.dataset_id
 WHERE e.dataset_id=:dataset AND e.eligible=1 AND l.enabled=1
 AND l.assigned_at<:end AND (l.revoked_at IS NULL OR l.revoked_at>=:end)
 AND o.coverage_known=1 AND o.task_count>0
 AND o.day>=date(:start) AND o.day<date(:end) AND o.day>=date(l.assigned_at)
), users AS (
 SELECT DISTINCT r.examiner_id FROM runs r JOIN eligible e ON e.id=r.examiner_id
 WHERE r.dataset_id=:dataset AND r.completed_at>=:start AND r.completed_at<:end
)
SELECT (SELECT COUNT(*) FROM users) AS numerator,COUNT(*) AS denominator,
 1.0*(SELECT COUNT(*) FROM users)/NULLIF(COUNT(*),0) AS meaningful_use_rate FROM eligible;

-- Survey sentiment and response coverage are distinct.
SELECT SUM(CASE WHEN clarity_rating>=4 THEN 1 ELSE 0 END) AS positive,
 COUNT(clarity_rating) AS valid_responses,COUNT(*) AS invitations,
 1.0*SUM(CASE WHEN clarity_rating>=4 THEN 1 ELSE 0 END)/NULLIF(COUNT(clarity_rating),0) AS positive_rate,
 1.0*COUNT(clarity_rating)/NULLIF(COUNT(*),0) AS response_rate
FROM feedback WHERE dataset_id=:dataset AND invited_at>=:start AND invited_at<:end;

-- Latest human reported finding state at the cutoff; source content remains immutable.
WITH ranked AS (
 SELECT finding_id,event_type,ROW_NUMBER() OVER(PARTITION BY finding_id ORDER BY occurred_at DESC,recorded_at DESC,id DESC) AS rn
 FROM workflow_events WHERE dataset_id=:dataset AND occurred_at<:end
 AND event_type IN ('finding_reported_addressed','finding_reopened')
)
SELECT f.category,COUNT(*) AS findings,
 SUM(CASE WHEN r.event_type='finding_reported_addressed' THEN 1 ELSE 0 END) AS reported_addressed
FROM findings f LEFT JOIN ranked r ON r.finding_id=f.id AND r.rn=1
WHERE f.dataset_id=:dataset AND f.opened_at<:end GROUP BY f.category;
-- Do not count normal_external_wait as an established internal bottleneck.
