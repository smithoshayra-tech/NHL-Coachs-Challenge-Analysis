// Business rules from NHL Rule 38 (2026-27 rulebook). Used by the prototype and by the tests.
const TYPES = ['Offside','Goaltender interference','Missed stoppage','Puck over glass'];
const lateWindow = r => r.period > 3 || (r.period === 3 && r.elapsed >= 1140);
function priorFailed(r, log) {
  return log.filter(x => x.game === r.game && x.team === r.team && x.initiator === 'Coach' && x.ruling === 'Stands'
    && (x.period < r.period || (x.period === r.period && x.elapsed < r.elapsed))).length;
}
function penaltyFor(r, log) { return (r.initiator === 'Coach' && r.ruling === 'Stands') ? (priorFailed(r, log) ? 4 : 2) : 0; }
function validate(r, log = [], opts = {}) {
  const errors = [], warnings = [];
  for (const [k, label] of [['game','Game'],['team','Team'],['ruling','Ruling'],['onIce','On-ice call']])
    if (!r[k]) errors.push(`${label} is required (BR-06)`);
  if (!TYPES.includes(r.type)) errors.push('Challenge type must be one of the four in Rule 38.2 (BR-03)');
  if (!Number.isInteger(r.period) || r.period < 1) errors.push('Period must be 1 or higher (BR-07)');
  const max = (r.period > 3 && !opts.playoffs) ? 300 : 1200;
  if (!(r.elapsed >= 0 && r.elapsed <= max)) errors.push(`Time elapsed must be between 0 and ${max} seconds (BR-07)`);
  if (r.initiator === 'Coach' && lateWindow(r)) errors.push('Final minute and overtime reviews start in the Situation Room, not with a coach (BR-01)');
  if (r.initiator === 'League' && !lateWindow(r)) warnings.push('League review outside the final minute or overtime: confirm the reason (BR-02)');
  if (['Offside','Missed stoppage'].includes(r.type) && r.onIce && r.onIce !== 'Goal') errors.push(`${r.type} can only be reviewed after a goal (BR-04)`);
  if (r.type === 'Goaltender interference' && r.onIce && !['Goal','No goal'].includes(r.onIce)) errors.push('Interference needs an on-ice call of Goal or No goal (BR-04)');
  if (r.type === 'Puck over glass' && r.onIce && r.onIce !== 'Penalty') errors.push('Puck over glass can only rescind a called penalty (BR-04)');
  if (log.some(x => x.game === r.game && x.team === r.team && x.period === r.period && x.elapsed === r.elapsed))
    errors.push('This team already has a review at this stoppage (BR-05)');
  return { errors, warnings, penaltyMinutes: penaltyFor(r, log) };
}
if (typeof module !== 'undefined') module.exports = { TYPES, validate, penaltyFor, lateWindow };
