"""Held-out check on published case reports where the snake was identified (none of these were used to set the numbers).
Only findings stated in the abstract are entered; everything else is left unknown."""
import engine
C = [  # (PMID, truth, region, findings, hours)
 ('8036678',  'hump_nosed_viper', 'sri_lanka', dict(local_swelling=True, incoagulable_20wbct=True, spontaneous_bleeding=True, kidney_injury=True), 48),
 ('36229382a','hump_nosed_viper', 'south_west_ghats', dict(incoagulable_20wbct=True, kidney_injury=True), 48),
 ('36229382b','hump_nosed_viper', 'south_west_ghats', dict(incoagulable_20wbct=True, kidney_injury=True, spontaneous_bleeding=True), 72),
 ('36229382c','hump_nosed_viper', 'south_west_ghats', dict(incoagulable_20wbct=True), 6),
 ('21967813', 'hump_nosed_viper', 'sri_lanka', dict(incoagulable_20wbct=True, kidney_injury=True), 48),
 ('30071895', 'hump_nosed_viper', 'sri_lanka', dict(incoagulable_20wbct=False, kidney_injury=False), 48),
 ('34345431', 'saw_scaled_viper', 'sri_lanka', dict(incoagulable_20wbct=True), 24),
 ('39872174', 'saw_scaled_viper', 'west_dry', dict(incoagulable_20wbct=True), 24),
 ('24237800', 'common_krait', 'sri_lanka', dict(sleeping_on_floor=True, ptosis_paralysis=True), 6),
 ('24237800@2h', 'common_krait', 'sri_lanka', dict(sleeping_on_floor=True, local_swelling=False, incoagulable_20wbct=False, ptosis_paralysis=False), 2),
 ('36081963', 'common_krait', 'india_unknown', dict(local_swelling=True, bite_on_hand=True, ptosis_paralysis=True), 6),
 ('21459541', 'russells_viper', 'india_unknown', dict(incoagulable_20wbct=True, spontaneous_bleeding=True), 24)]
top1 = top2 = 0
for pmid, truth, reg, f, h in C:
    post, _ = engine.assess(reg, f, h); r = list(post); top1 += r[0] == truth; top2 += truth in r[:2]
    print(f'{pmid:12s} true={truth:17s} rank={r.index(truth)+1}  p={post[truth]:.0%}   top: ' + ', '.join(f'{s} {p:.0%}' for s, p in list(post.items())[:3]))
print(f'\n{len(C)} cases: correct first choice {top1}/{len(C)}, true snake in top two {top2}/{len(C)}')
