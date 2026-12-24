# Build log

Gate: one line, 1-160 characters, naming bun, patty and cheese; judge picks tastiest + closest to classic McDonald's cheeseburger (soft plain/sesame bun, thin beef patty, American cheese, pickles, diced onion, ketchup, mustard; concrete amounts/cooking detail; followable order; vivid wording).

## Candidates drafted (all first drafts over 160, compressed telegraphically)

1. Toast soft plain bun; smash 45g 80/20 beef paper-thin at 230C, salt, 60s till lacy-crisp; American cheese, 2 pickles, diced onion, ketchup, mustard; wrap 45s to steam-melt. (172, over gate)
2. Steam-toast plain bun till pillowy; smash 45g chuck thin on 230C steel, salt+pepper, 60s lacy-crisp; American cheese slumping over edges, 2 pickles, onion, ketchup, mustard; wrap 45s. (183, over)
3. 45g 80/20 chuck smashed thin at 230C for 60s, salted, lacy edges; American cheese, 2 dill pickles, diced onion, ketchup, mustard on a steamed plain bun; wrap 45s till cheese slumps. (181, over)
4. Toast plain bun; 45g beef smashed paper-thin, 60s at 230C, crisp lace, juicy centre; American cheese, 2 pickles, rehydrated onion, ketchup, mustard; wrap 45s; if cheese stays stiff, steam 10s more. (197, over)
5. Pillowy plain bun, toasted; 45g chuck smashed thin, salt, 60s sear, crisp edges; molten American cheese, 2 crunchy pickles, diced onion, ketchup, mustard; wrap 45s-brother steals it, make two. (192, over)
6. Smash 45g 80/20 chuck thin on smoking 230C steel, salt+pepper, 60s; American cheese, 2 pickles, diced onion, ketchup, mustard, steamed plain bun; wrap 45s till corners droop, else 10s more. (189, over)
7. Plain bun steamed soft; 45g patty pressed thin, seared 60s till edges crisp and centre juicy; American cheese, 2 pickles, onion, ketchup, mustard; wrap 45s; Dad audits the pickles, then steals a bite. (200, over)
8. Toast bun cut-side 20s; smash 45g beef thin at 230C, salt, flip at 45s, American cheese on top; 2 pickles, diced onion, ketchup, mustard; wrap 45s so bun, cheese and patty meld. (177, over)
9. 45g chuck, smashed thin, 230C, 60s, salt+pepper, lacy-crisp rim, juicy middle; American cheese melted over, 2 pickles, diced onion, ketchup, mustard on pillowy plain bun; wrap 45s, eat hot. (189, over)
10. Steam plain bun; sear 45g thin patty 60s at 230C, salt; American cheese, 2 dill pickles, reconstituted onion, ketchup, mustard; wrap 45s-cheese slumped, bun pillowy, edges still crisp. (184, over)

## Compression decisions
- Kept exact anchors: 45g, 80/20 chuck, 230C/60s, 2 pickles, wrap45s, +10s fallback.
- Kept texture contrast: lacy-crisp edges vs soft bun vs slumped cheese.
- Kept checkpoint+fallback: wrap till slumped, or +10s.
- Kept family actor closer: Dad steals it-make two (memorable, <=6-word punch).
- Dropped to fit 160: diced (onion stays), pepper, explicit toast/steam verb (wrap implies steam-melt), spaces after commas in the ingredient run.
- No non-classic ingredients (no lettuce/tomato/bacon/special sauce) so resemblance is unbroken.

## Tests
- v1 tested twice, byte-identical, gate pass; then one genuine revision (see below) and re-test.
- Negative test: guard rejects blank / multi-line / >160 / missing bun-cheese-pickles.

## Revision
- v1 ended 'plain bun;...Dad steals it.' (152 chars). Revised to 'soft bun' for texture contrast against lacy-crisp and added '-make two' so the theft has a consequence; final line exactly 160 chars.
