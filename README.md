# Papyrus Boundary Reader

Which CT sections deserve a second look? This offline tool ranks ambiguous papyrus boundaries by how far two perpendicular paths disagree. It leaves the surface untouched.

**Try it.** [Download the reader](https://github.com/estona815/papyrus-boundary-reader/raw/refs/heads/main/reader.html) and open the saved HTML locally. No server, network, account or GPU is needed. The reader includes 723 examples from 36 tiles across PHerc0009B, PHerc0139, PHerc0343P, PHerc0500P2, PHerc0814 and PHerc0841. No new text is reported.

1. For a blind reading, click the central boundary depth on either section. Use up/down to refine it by 0.1 voxel. Save your readings as JSON before closing the tab.
2. For a quick comparison, click **판독 없이 방법 비교** (compare without recording) and confirm. This reveals suggestions and disables new readings. Use a fresh tab for a blind session.
3. Select **단면 불일치 영역** (region), then check **단면 차이 큰 순** (largest disagreement first). Use **처음** (first), **이전** (back) and **다음 단면 불일치** (next). White marks the intensity peak, gold the neighbour median and green the proposed depth. Pink is an optional experimental alternative.

[Download the paired gallery](https://github.com/estona815/papyrus-boundary-reader/raw/refs/heads/main/comparison.html) to compare original order on the left with ranked on the right. Expand a region to see XZ above YZ. Orange indicates a difference above two voxels from the registered second scan.

## Evidence

Across 25 regions and equal review budgets of 59 positions per ordering, ranking exposed 18 large differences versus 11 in the original order. This retrospective comparison uses matched positions. Across the first 60 unfiltered flagged positions the respective counts were four and three, with most outcomes unknown. [Study and failure cases](study.md) explains why automatic replacement was rejected.

Run `python3 -B reproduce.py` from this folder. It recomputes the two paths from embedded 41 by 22 pixel profiles and compares rankings using precomputed reference distances in paired.csv. It does not recreate registration or establish ground truth. Paths.py uses signed intensity differences, a one-voxel step limit and a median absolute gradient penalty. To adapt it, supply two concatenated row-major 8-bit sections (XZ then YZ, base64 field p), depth origin z0, boundary polarity sign, tile and position i, and peak, med and mix depths. See the data records in reader.html.

## Attribution

Original software and documentation by Kwon Jun, developed with Codex assistance, under [MIT](LICENSE). The data in paired.csv and the CT extracts, transformations and overlays embedded in both HTML files are separately licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Source: Giorgio Angelotti et al., [Vesuvius Challenge – CT Scans of Herculaneum Papyri](https://scrollprize.org/data), [source license](https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/LICENSE.txt). Changes include cropping, contrast adjustment, depth estimates and markers. No model training or fine-tuning was used.
