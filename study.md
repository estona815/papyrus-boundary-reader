# Finding disputed papyrus boundaries before spending a review session

A reviewer looking for a layer boundary can spend most of a session checking easy sites. This offline reader uses two perpendicular CT sections to suggest where a second look may be useful. It keeps the original depth intact. The same scan can contain several strong interfaces, so a strong edge alone is a poor reason to move a surface.

## How to try it

Open the reader offline. To record a blind pass, choose a depth on the central column or mark the site uncertain. Save the readings before opening comparison mode. To inspect the proposed order directly, open comparison mode, choose a region, and toggle the checkbox labelled 단면 차이 큰 순. Use 처음 to return to the first site. The top section runs along X and the bottom along Y. The coloured markers can be hidden to inspect the underlying CT. Comparison mode prevents further blind entries in that tab.

## What changed

For each of 723 sites, a path follows the signed intensity change from each margin towards the centre. A step can move by at most one depth voxel and pays a penalty proportional to the local gradient scale. Each orientation combines paths from opposite margins. The reader flags the 403 sites where the two depth proposals differ by more than one voxel. It can sort those sites by decreasing absolute disagreement within any of 33 regions. The ordering uses only the first scan.

## What the comparison shows

We compared the existing depth with a registered second-scan peak wherever a match was available. Among 279 matched sites, 32 of 141 flagged sites and 16 of 138 other sites differed by more than two voxels. Replacing depths simply because the two orientations agreed increased the number of large discrepancies on the 138 sites from 16 to 45. We discarded that change.

We also tested a joint path across four directions at 18 matched sites where the initial peak and neighbourhood median differed by more than 1.5 voxels. Mean distance to the second scan fell from 3.513 to 2.892 voxels, but one site accounted for nearly all of the net reduction. Median distance rose from 0.371 to 0.636. Three sites moved inside the two-voxel limit and four moved outside it, increasing the count above the limit from six to seven. At three of the four new misses, the two orientations diverged by more than one voxel. At the fourth, they agreed within one voxel yet the joint path still missed the reference by 3.63 voxels. We show this path as an optional comparison marker and keep the original depth.

For a retrospective comparison we selected regions containing at least two matched flagged sites. In each of 25 regions we inspected the first half of the matched flagged sites, rounding down, under each ordering. At 59 positions per order, the original deterministic order exposed 11 large discrepancies and the proposed order exposed 18. Nine regions improved, three worsened and thirteen tied. The accompanying side-by-side viewer shows every selection, including regressions.

A reviewer cannot know which sites will match in advance. Across the first 60 flagged positions without filtering on match availability, the original order exposed three known discrepancies among 21 matches and the proposed order exposed four among 18. The remaining positions have unknown outcomes.

## Limits

These are repeat-scan differences on previously examined data. Registration error and adjacent layers can both produce differences. We have no independent reader study, measured time savings, confirmed ink labels or newly recovered text. No model was trained. The next useful test is an independent review of new regions with a fixed time budget and adjudication of disputed boundaries.
