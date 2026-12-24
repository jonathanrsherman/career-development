export function metrics(data, day=60, team='All teams') {
  const match=x=>team==='All teams'||x.team===team;
  const users=data.users.filter(u=>u.eligibleDay<=day&&match(u));
  const ids=new Set(users.map(u=>u.id));
  const tasks=data.tasks.filter(t=>t.day<=day&&ids.has(t.userId));
  const approved=tasks.filter(t=>t.status==='Approved');
  const active=new Set(tasks.filter(t=>t.day>day-14).map(t=>t.userId));
  const repeats=users.filter(u=>new Set(approved.filter(t=>t.userId===u.id).map(t=>t.day)).size>=2);
  const sum=(a,k)=>a.reduce((s,x)=>s+x[k],0);
  const effort=t=>t.draftMinutes+t.reviewMinutes+t.correctionMinutes;
  const median=a=>{a=[...a].sort((a,b)=>a-b);return a.length?(a[Math.floor((a.length-1)/2)]+a[Math.ceil((a.length-1)/2)])/2:null;};
  const issues=data.issues.filter(i=>i.day<=day&&match(i));
  const closed=issues.filter(i=>i.closedDay!==null&&i.closedDay<=day);
  const surveys=data.surveys.filter(s=>s.day<=day&&ids.has(s.userId));
  const baseline=sum(tasks,'baselineMinutes'),actual=tasks.reduce((s,t)=>s+effort(t),0);
  return {users,tasks,approved,eligible:users.length,activated:users.filter(u=>u.activatedDay<=day).length,trained:users.filter(u=>u.trainedDay<=day).length,active:active.size,repeats:repeats.length,repeatRate:users.length?repeats.length/users.length:null,medianBaseline:median(tasks.map(t=>t.baselineMinutes)),medianActual:median(tasks.map(effort)),savedHours:tasks.length?(baseline-actual)/60:null,reduction:baseline?(baseline-actual)/baseline:null,approvalRate:tasks.length?approved.length/tasks.length:null,unsupported:sum(approved,'unsupportedFinalClaims'),issues,openIssues:issues.length-closed.length,resolutionDays:closed.length?closed.reduce((s,i)=>s+i.closedDay-i.day,0)/closed.length:null,clarity:surveys.length?surveys.filter(s=>s.clarity>=4).length/surveys.length:null,surveyCount:surveys.length,cost:sum(tasks,'simulatedApiCost')};
}
export function csv(rows){if(!rows.length)return '';const keys=Object.keys(rows[0]);const cell=v=>'"'+String(typeof v==='object'&&v!==null?JSON.stringify(v):v??'').replaceAll('"','""')+'"';return [keys.map(cell).join(','),...rows.map(r=>keys.map(k=>cell(r[k])).join(','))].join('\r\n');}
