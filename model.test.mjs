import test from 'node:test';import assert from 'node:assert/strict';import {calculate,inquiry} from './model.mjs';
const base={service:'interior',area:250,rate:100,materials:2000,reserve:10,start:'2028-02-27',days:[3,10,4,1]};
test('budget calculations',()=>{const r=calculate(base);assert.equal(r.subtotal,27000);assert.equal(r.contingency,2700);assert.equal(r.total,29700);});
test('sequential dates across leap day',()=>{const r=calculate(base);assert.equal(r.duration,18);assert.equal(r.phases[0].end,'2028-02-29');assert.equal(r.phases[1].start,'2028-03-01');assert.equal(r.end,'2028-03-15');});
test('reject invalid dates, amounts and durations',()=>{for(const patch of [{start:'2027-02-29'},{start:'bad'},{rate:0},{reserve:51},{area:1.5},{days:[1,1,0,1]},{days:[1]},{service:'bad'}])assert.throws(()=>calculate({...base,...patch}));});
test('zero reserve and min values',()=>assert.equal(calculate({...base,area:1,rate:1,materials:0,reserve:0,days:[1,1,1,1]}).total,1));
test('inquiry validation',()=>{assert.match(inquiry('Kitchen project'),/not submitted or booked/);assert.throws(()=>inquiry(' '));assert.throws(()=>inquiry('a'.repeat(4001)));});
