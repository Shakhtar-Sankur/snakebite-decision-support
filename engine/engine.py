"""Snakebite decision-support engine v0.1 (RESEARCH PROTOTYPE, NOT FOR CLINICAL USE).
Bayesian: region prior x likelihood of each observed finding, with time since bite (a finding that has not
appeared yet is weak evidence early on, strong evidence later). Treatment advice is NOT from the model: it is
the fixed rule set of India's Standard Treatment Guidelines, applied to the findings actually observed."""
import json, math, os
E = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'evidence.json')))
SP = list(E['species'])
# hours by which ~63% of eventual cases show the finding (ASSUMED onset scales; circumstance features have none)
TAU = {'local_swelling': 1.0, 'abdominal_pain': 1.0, 'incoagulable_20wbct': 3.0, 'ptosis_paralysis': 4.0,
       'spontaneous_bleeding': 6.0, 'necrosis_blisters': 24.0, 'kidney_injury': 24.0}
def onset(f, h): return 1.0 if f not in TAU or h is None else 1 - math.exp(-max(h, 0) / TAU[f])
TEMPER = 0.6   # ASSUMED: findings are correlated, so each one counts as 0.6 of an independent finding (avoids false 100%)
def assess(region, findings, hours=None):
    """findings: {feature: True/False}; features not entered are unknown and ignored."""
    R = E['regions'][region]; logp = {}
    for s in SP:
        w = R['w'].get(s, 0)
        if w <= 0: continue
        lp = math.log(w)
        for f, present in findings.items():
            p = E['features'][f]['p'][s][0]
            if f == 'ptosis_paralysis' and s == 'russells_viper' and not R['rv_neuro']: p = 0.05   # ASSUMED outside SL/S India
            q = p * onset(f, hours)
            lp += TEMPER * math.log(q if present else 1 - q)
        logp[s] = lp
    m = max(logp.values()); z = sum(math.exp(v - m) for v in logp.values())
    post = {s: math.exp(v - m) / z for s, v in sorted(logp.items(), key=lambda kv: -kv[1])}
    return post, advice(post, findings, hours)
def advice(post, f, hours):
    a = []
    systemic = [k for k in ('incoagulable_20wbct', 'spontaneous_bleeding', 'ptosis_paralysis', 'kidney_injury') if f.get(k)]
    if systemic:
        a.append('Signs of systemic envenoming present (' + ', '.join(E['features'][k]['label'] for k in systemic) + '): '
                 'India STG indicates anti-snake venom (ASV). Decision rests with the treating doctor.')
    elif f.get('local_swelling'):
        a.append('Local swelling only: India STG gives ASV only if swelling is rapidly progressive. Repeat 20WBCT and neuro checks.')
    else:
        a.append('No envenoming signs yet: observe at least 24 h with repeated 20WBCT and neuro checks (krait signs can be delayed).')
    elapid = post.get('common_krait', 0) + post.get('spectacled_cobra', 0) + post.get('monocled_cobra', 0)
    if elapid > 0.2: a.append(f'Neurotoxic snake likely ({elapid:.0%}): watch breathing closely; be ready for ventilation; neostigmine trial per STG if paralysis.')
    if post.get('common_krait', 0) > 0.2: a.append('Krait possible: deterioration can occur with no bite mark or swelling; do not discharge early.')
    if post.get('hump_nosed_viper', 0) > 0.2: a.append('Hump-nosed pit viper possible: Indian polyvalent ASV is not raised against it and has not shown benefit (A08H, R25); weigh reaction risk.')
    if post.get('russells_viper', 0) > 0.3: a.append('Russell\'s viper likely: monitor urine output and kidney function closely (acute kidney injury common).')
    if post.get('non_venomous', 0) > 0.6 and not systemic: a.append('Non-venomous/dry bite most likely so far, but this is never certain before 24 h of observation.')
    return a
if __name__ == '__main__':
    for title, reg, f, h in [
        ('Night, asleep on floor, no swelling, abdominal pain, ptosis', 'east', dict(sleeping_on_floor=True, local_swelling=False, abdominal_pain=True, ptosis_paralysis=True), 4),
        ('Paddy field, foot, swelling, blood not clotting', 'north', dict(sleeping_on_floor=False, local_swelling=True, incoagulable_20wbct=True, ptosis_paralysis=False), 3),
        ('Kerala garden, hand, swelling + blisters, clotting normal', 'south_west_ghats', dict(bite_on_hand=True, local_swelling=True, necrosis_blisters=True, incoagulable_20wbct=False, ptosis_paralysis=False), 12),
        ('Bite 30 min ago, nothing yet', 'east', dict(local_swelling=False, incoagulable_20wbct=False, ptosis_paralysis=False), 0.5),
        ('Same, 24 h later, still nothing', 'east', dict(local_swelling=False, incoagulable_20wbct=False, ptosis_paralysis=False, abdominal_pain=False), 24)]:
        post, adv = assess(reg, f, h)
        print('\n#', title, f'({reg}, {h} h)'); print('  ', ', '.join(f'{E["species"][s]["name"].split(" (")[0]} {p:.0%}' for s, p in list(post.items())[:4]))
        for x in adv: print('   -', x)
