import test from 'node:test';import assert from 'node:assert/strict';import {initial,model,stages} from './engagement-model.js';
test('queue conservation across the journey',()=>{const p=initial(),m=model(p),opening=stages.reduce((n,s)=>n+s.queue,0);assert.equal(m.queue+m.issued,opening+p.arrivals*p.horizon);assert.ok(m.rows.every(r=>r.closing>=0));});
test('adoption readiness uses bottleneck not summed counts',()=>{const p=initial();p.access=10;p.trained=9;p.reviewCoverage=4;assert.equal(model(p).adoption,4);assert.equal(model(p).gaps,7);});
test('capacity improvement reduces local queue and shifts work downstream',()=>{const p=initial(),b=model(p);p.stages[5].capacity=60;const m=model(p);assert.ok(m.rows[5].closing<b.rows[5].closing);assert.ok(m.issued>=b.issued);});
test('time savings alter costs not operational throughput',()=>{const p=initial(),b=model(p);p.minutesSaved=10;const m=model(p);assert.equal(m.queue,b.queue);assert.ok(m.cost<b.cost);});
test('gate checkboxes never produce official approvals or alter metrics',()=>{const p=initial(),b=model(p);p.gateChecks['0-0']=true;assert.deepEqual(model(p),b);});
