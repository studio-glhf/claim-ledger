## 2027-01-02 (segmentation Landmarks, batch 1)
- CL-0073: PSPNet with a ResNet-50 backbone, 41.68 mIoU and 80.04 pixel accuracy on ADE20K validation at single scale (paper Table 3; Table 4 repeats the pair), partially replicated. Two outside codebases retrain from pretrained ResNet-50 weights and land below it: MMSegmentation's R-50-D8 at 512x512 over 80,000 iterations gives 41.13 mIoU, and its log backs that with 1,590 training records to iteration 79,950 and 10 validation entries ending at 41.134 mIoU, mAcc 0.51415 and aAcc 0.79919; GluonCV's zoo lists psp_resnet50_ade at 41.5/80.1, while its linked 120-epoch log peaks at 41.4 mIoU and ends at 41.4/78.6, so the zoo row and the log are recorded separately. Neither run is the paper's recipe: Caffe at lr 0.01, poly 0.9, weight decay 0.0001, batch 16 and 150,000 iterations with no ADE20K crop size or test transform stated, against weight decay 0.0005 and a 512 crop with a keep-ratio test in MMSegmentation and the default 480 crop and 520 base in GluonCV. The 42.78 multi-scale row, the deeper backbones, the 41.94 multi-scale-plus-flip and 42.48 160k MMSegmentation rows and the challenge test-set scores are excluded. The authors' pspnet50_ADE20K.caffemodel has no outside re-evaluation on record here, so the released artifact is untested.

## 2027-01-02 (vision Landmarks, batch 1)
- CL-0072: RT-DETR-R50 (ResNet-50-vd, 640) at 53.1 box AP on COCO val2017, replicated by an outside retrain. Paper and the official Paddle table give 53.1 and 71.3 AP50 on a 6x schedule. The MMDetection port by flytocc, still an open pull request, releases a log running 72 epochs from an epoch-1 loss with best 0.5311 at epoch 64 and 0.5305 at epoch 72 (AP50 0.7128, AP75 0.5729, AP_S 0.3487, AP_M 0.5769, AP_L 0.7031). The log reports four RTX 5090 GPUs at dataloader batch 4, total 16, while the asset is named 1xb16 and the config 8xb2, so the labels agree on the total and disagree on the split; the same contributor's separate one-V100 AMP run reports a 52.9 to 53.1 range, and both are treated as one outside implementation. Box AP only: the 108 FPS on T4 claim and the HGNetv2-L row are excluded.

## 2027-01-01 (segmentation Landmarks, batch 1)
- CL-0071: SegFormer-B0, 37.4 mIoU on ADE20K validation at single scale, replicated by an independent retrain. The paper's Table 2 gives 37.4 single-scale with 3.8M parameters and 8.4G FLOPs, and Table 1(a) gives 37.4 single-scale and 38.0 multi-scale. MMSegmentation's port, added in pull request 599 by an outside contributor, lists 37.41 single-scale, and its log carries 3,190 training records from loss 4.06 at iteration 50 to 0.46 at 159,950 with 10 validation entries ending at mIoU 0.3741. The 38.34 multi-scale plus flip row and the 38.1 aligned-resize row are different test protocols and are excluded, preprocessing is not asserted identical to the authors', and the scope is a retrain of the segmentation model from pretrained MiT-B0 weights, not of the backbone pretraining. Issue 54's 36.8 is context only.

## 2026-12-31 (vision Landmarks, batch 2)
- CL-0070: YOLOX-S at 640, 40.5 AP in the Megvii Standard Models zoo, partially replicated. Three outside looks land near but not on it: MMDetection's README states 40.5 and links a log whose 44 validation rows peak and end at 40.3, and the same page reports 40.3 from a retrain with the official code at commit 38c633 plus a 0.3 to 0.8 AP gap against Megvii; a parity project's fp32 re-evaluation on all 5,000 val2017 images gives 40.45, shown as 40.5 with delta -0.05, without documenting which converted checkpoint it used; issue #8200's 38.0 is context with no pinned log. The paper's 39.6 comparison-table row is kept apart from the zoo figure. No independently logged run matches the zoo figure at full precision, and the gap is recorded as unexplained. Precision fix the same day: the zoo row is 40.5 mAP on val and 40.5 mAP on test at IoU 0.50:0.95 with 9.8 ms V100 latency, 9.0M parameters and 26.8 GFLOPs, rather than 40.5 AP50 with the parameter, FLOP and speed columns swapped, and the closing sentence says no independently logged run matches at full precision rather than that no run lands on 40.5. Further refinement the same day: the parity project's run record is now cited directly, naming the downstream weights file LibreYOLOXs.pt and software commit 24143e52 with mAP@.50:.95 of 0.404489 over 5,000 images at batch 1, 640 input, confidence 0.001 and NMS 0.65, and the NOTICE recording that the weights derive from Megvii YOLOX; the entry says the record does not pin the upstream checkpoint, conversion or hash, notes that 0.404489 reads 40.4 at one decimal and is shown as 40.5 after rounding to hundredths, and replaces the full-precision framing with the 0.05 gap against a reference the zoo never publishes unrounded.

## 2026-12-31 (vision Landmarks, batch 1)
- CL-0069: Detectron2's RetinaNet R50-FPN 1x baseline, 37.4 box AP on COCO val2017, replicated at the released-checkpoint level. MODEL_ZOO.md gives 37.4 for model id 190397773. Issue #2098 has an outside user evaluating the published model_final_bfca0b.pkl with --eval-only and reporting 37.424 with 56.715/40.272/23.132/41.593/48.300, matching the zoo, and separately reporting 34.353 from a retrain with IMS_PER_BATCH 8 and BASE_LR 0.005 over the same 90,000 steps; a maintainer notes half the batch needs twice the iterations and no corrected run was posted, so the gap stays unexplained and the retrain is recorded as context. The verdict covers the published checkpoint, not the training recipe.

## 2026-12-30 (vision Landmarks, batch 1)
- CL-0068: FCOS improved ResNet-50-FPN 1x, 38.7 box AP in the authors' zoo, replicated by an independent retrain. The zoo table's AP column is labelled minival, and its config trains on coco_2014_train plus valminusminival with 90,000 iterations, tests minival, and enables normalized regression targets, centerness on regression, center sampling radius 1.5 and GIoU. MMDetection's implementation of the same named recipe logs 12 per-epoch validations ending at epoch 12 with 0.387/0.574/0.418/0.229/0.425/0.501 on the COCO 2017 config. Same day, evidence upgrade from a manifest comparison: Detectron's instances_minival2014.json and the official instances_val2017.json hold the same 5,000 image IDs and the same 36,781 records as an unordered multiset of image, category, box and crowd flag, with identical small/medium/large counts of 15,315/12,569/8,897 and 416 area values differing by about 5e-5, so the evaluation sets are equivalent at that level; training data, the 90,000-iteration schedule against 12 epochs, and the codebase still differ, so the entry calls it one matched-score retrain on the same evaluation set, not a protocol rerun, and does not cite the ICCV paper's table as the claim source. Precision fix the same day: the entry says the training configurations and schedules differ, not the training data, because only the evaluation manifests were compared and the training sets' equivalence is unverified.

## 2026-12-29 (vision Landmarks, batch 2)
- CL-0067: Detectron2's Mask R-CNN R50-FPN 1x baseline, 38.6 box AP and 35.2 mask AP on COCO val2017, replicated at the released-checkpoint level. MODEL_ZOO.md gives 38.6/35.2 for model id 137260431 and 41.0/37.2 for the 3x row, 137849600, among baselines trained in September-October 2019. Arcon Corporation's research page loads the checkpoint through model_zoo and evaluates with Detectron2's own COCOEvaluator on coco_2017_val, printing 0.386/0.352 and 0.410/0.372, so both columns match, with the 3x config not separately printed. Because the evaluator uses the official code and weights, the entry says this tests reproducibility rather than portability, and it does not claim the 2017 paper's table was reproduced. MMDetection's own R50-FPN training, 38.2/34.7 at 1x and 40.9/37.1 at 3x, is cross-implementation context, with its multi-scale poly 3x schedule recorded as not like-for-like. Precision fix the same day: the gap is stated per column, 0.4 on box and 0.5 on mask at 1x and 0.1 on both at 3x, rather than as a 0.4-0.5 gap across both rows, and Arcon is described as documenting no overlap rather than having none, since the page credits no individual author.

## 2026-12-29 (vision Landmarks, batch 1)
- CL-0066: DINO 4-scale ResNet-50 at 12 epochs, 49.0 box AP on COCO val2017, replicated by an outside retrain. Paper Table 1 gives 49.0 with 66.6/53.5/32.0/52.3/63.0 and 47M parameters; the abstract's 49.4 is the 5-scale row and is kept out, as is the better-hyper 4-scale variant at 50.1. MMDetection's implementation, added by an outside student contributor in pull request 9149, logs 12 per-epoch validations ending at epoch 12 with 0.490/0.664/0.533/0.314/0.522/0.640, matching the aggregate and within 0.2 on AP50 and AP75 while size buckets differ by up to a point. Scope stated: one logged retrain from an ImageNet-pretrained ResNet-50, not multiple teams, and nothing here confirms 49.4; the page's warning of about 0.4 mAP fluctuation is recorded.

## 2026-12-28 (vision Landmarks, batch 2)
- CL-0065: Deformable DETR base multi-scale ResNet-50 at 50 epochs, replicated at the training-reproduction level, the first entry of that kind in the ledger. Paper Table 1 gives 43.8 with 62.6/47.7/26.4/47.1/58.0, 40M parameters and 173G FLOPs; the authors' README gives 44.5 with 27.1/47.6/59.6 for the same configuration, so the two first-party numbers differ by 0.7 and both are stated. Two OpenMMLab retrains: the 2021 run logs 50 per-epoch validations ending at 0.445/0.632/0.489/0.280/0.478/0.588, and the 2022 rerun ends at 0.443/0.632/0.486/0.268/0.477/0.588, with the config page noting about 0.3 mAP of fluctuation. Protocol matches the base row (300 queries, four feature levels, no refinement, no two-stage, 50 epochs, decay at 40, batch 32); differences recorded are AdamW with gradient clipping where the paper says Adam, and size buckets moving about a point either way. Refinement and two-stage rows and the 10x-epochs comparison are excluded.

## 2026-12-28 (vision Landmarks, batch 1)
- CL-0064: DETR with a ResNet-50 backbone, 42.0 box AP on COCO val2017 after 500 epochs, replicated at the released-checkpoint portability level. Table 1 gives 42.0 with 62.4/44.2/20.5/45.8/61.1 and 86 GFLOPs at 28 FPS, and the implementation section states 500 epochs for the main comparison against 300 for ablations; a DETR author confirms in issue #61 that the 300-epoch ablation is 40.6. Outside check: detrex converts the official detr-r50-e632da11.pth, named by URL in its conversion command, evaluates it with --eval-only, and lists 42.0 for the converted weights on coco_2017_val; its DC5 row at 43.4 against the paper's 43.3 is consistent with its own evaluation, though no log is published. Not a retrain. MMDetection's 39.9 is a 150-epoch schedule from its own training and is recorded as a different measurement, not a shortfall. Same day, addendum: a second outside evaluation, the University of Patras hands-on study (arXiv 2512.09579) reports DETR-ResNet-50 at 0.420 mAP, 0.623 AP50 and 0.442 AP75 in its Table VI, and its notebook loads facebook/detr-resnet-50 through Transformers over the full val2017 split at threshold 0 with the COCO evaluator; its Table II lists the paper's published 0.420/0.624/0.442 separately, so 0.623 is its own measurement. A Hugging Face discussion where a user got 39.7 from the generic pipeline is recorded as context, with the maintainer's note that the pipeline applies a default threshold and no paired run to establish the cause.

## 2026-12-27 (language-model Landmarks, batch 2)
- CL-0063: ALiBi's 1.3B CC100+RoBERTa comparison, untested. Table 11 has ALiBi trained at 1,024 reaching 8.92 validation perplexity at 2,048 against 9.01 for a sinusoidal model trained at 2,048, at equal wall time, 26.2 GB against 29.3 GB, with 50.0k against 44.2k updates; the 1,024-token pair is 9.30 against 9.24. Table 12 at a matched 50,000 updates reverses the 2,048 result, 8.83 for the sinusoidal baseline against 8.92 for ALiBi, so the entry states both budgets rather than one. The repository releases WikiText-103 checkpoints only, so the 1.3B comparison models have no released artifact and the claim stays untested. Two outside works from the Cerebras team bound the general reading and are recorded as context, not reruns: BTLM-3B-8K section 3.6.3 finds ALiBi extrapolation degrading with training and a 2,048-phase checkpoint that cannot extrapolate past 2,048, and the position-interpolation paper finds 2K-trained BTLM and MPT baselines reaching roughly 2.5K-3K tokens. Precision fix the same day: the 5.9k hours are described as the figure listed under the table's Hours column for a shared time budget, with section 4.2 naming 128 V100 GPUs, rather than as wall-clock duration; and the entry now states that the 1,024-token comparison favours the sinusoidal baseline under both budgets, 9.24 against 9.30 at equal time and 9.15 against 9.16 at 50,000 updates, instead of calling it the same shape as the 2,048 reversal.

## 2026-12-27 (language-model Landmarks, batch 1)
- CL-0062: QLoRA's Guanaco-65B at 99.3% of ChatGPT on the zero-shot Vicuna benchmark under GPT-4 scoring, untested. Table 6 gives 96.7% with ChatGPT's answer first, 101.9% with the model's first and a 99.3% mean, 95% CI 4.4%, on the 80 Vicuna prompts used without modification, 4-bit at 41 GB. The released artifact is adapter-only (timdettmers/guanaco-65b needs the LLaMA weights) and the card notes the March 2023 commercial baselines. Outside evidence measures other things and is recorded as context: LMSYS scores Guanaco-65B at 6.41 on MT-Bench against 7.94 for GPT-3.5-turbo, and AlpacaEval gives guanaco-65b a 71.8% win rate over 805 AlpacaFarm instructions against text-davinci-003 (54.7% length controlled). No rerun of the same 80-prompt, GPT-4-scored protocol was found in the citing literature or the QLoRA issue tracker, so the entry stays untested; the landmark note says a judge-normalized ratio on one prompt set is not model parity. Precision fix the same day: the summary now says MT-Bench grades each answer on its own with GPT-3.5-turbo scored as a separate entry and AlpacaEval's reference is text-davinci-003, rather than saying neither reuses ChatGPT as a reference, and the 4.4% is described as the value listed in the table's 95% CI column rather than as a 4.4-point-wide interval.

## 2026-12-26 (language-model Landmarks, batch 1)
- CL-0061: Kaplan et al. compute-optimal allocation, N proportional to C^0.73 and D to C^0.27 with a raw fit of 0.88, partially replicated. Two independent reanalyses reproduce the coefficients under Kaplan's conventions: Porian et al. get 0.864 (0.82 to 0.90) on OpenWebText2 and 0.835 (0.82 to 0.85) on RefinedWeb against the raw 0.88, and 0.717 (0.71 to 0.72) against the adjusted 0.73; Pearce and Song get 0.74 and 0.26 in non-embedding parameters and compute against 0.73 and 0.27. Both then show the coefficient is convention-dependent: counting last-layer FLOPs gives 0.699 and 0.706, warmup scaled to model size 0.603 and 0.602, per-budget decay 0.574 and 0.571, per-size optimizer tuning 0.518 (0.49 to 0.54) and 0.497 (0.49 to 0.50), in line with Chinchilla's 0.50. Neither reruns Kaplan's own WebText2 training runs, so the numbers reproduce as re-derivations in other setups and the allocation conclusion does not survive the corrected conventions. Kaplan's Figure 14 plots both fits (N = 1.3e9 C_min^0.73 and N = 1.6e9 C^0.88) and equation 6.5 derives 0.71, verified from the rendered page, so the entry states all three and Porian's 0.717 is described as close to Kaplan's own derived 0.71. Kept separate from the Chinchilla entry, which concerns a failed refit of Approach 3. Precision fix the same day: the closing sentence now says the model-size and data exponents broadly reproduce under Kaplan's conventions, and that the loss, batch-size and step exponents are not established by those comparisons.

## 2026-12-26 (robot-learning Landmarks, batch 2)
- CL-0060: CLOVER on CALVIN ABC to D, partially replicated on CALVIN debug assets, because the chain count behind the run is unstated so the protocol match is unverified. Paper 3.53 with 96.0/83.5/70.8/57.5/45.4. Outside issue #3: software-renderer run 3.187 (94.8/79.1/61.8/47.7/35.3), then a GPU rerun on an RTX A6000 at 3.516 (95.6/83.5/70.0/57.1/45.4), 0.014 below the paper's mean with per-step deficits of 0.4/0.0/0.8/0.4/0.0. Precision fix the same day: the software-renderer run's denominator is pinned by its posted log, four workers of 250 chains each, whose per-worker rates average exactly to the reported 94.8/79.1/61.8/47.7/35.3 and 3.187; it is the GPU rerun's chain count that the thread does not state, so the unpinned-denominator limit attaches to the GPU rerun. The renderer change remains a reported difference, not a controlled cause.

## 2026-12-26 (robot-learning Landmarks, batch 1)
- CL-0059: VLA-Adapter on CALVIN ABC to D, untested. Paper 4.42 with 99.1/94.6/88.8/82.8/76.5; the outside IDR run reports 4.39 with 97.1/93.8/88.8/82.5/76.4, 0.03 below the mean, but names no checkpoint, and the official release publishes a CALVIN-ABC-Pro variant whose README says it conforms to the paper's pipeline. Base and Pro cannot be told apart from the evidence, so the near match is recorded without a verdict. The Pro row 4.50 and the modified +IDR 4.43 are excluded.

## 2026-12-25 (robot-learning Landmarks, batch 2)
- CL-0058: X-VLA on CALVIN ABC to D, partially replicated, separate from its LIBERO entry. Authors report 4.43 with 97.1/92.6/88.5/84.4/78.8; IDR, testing public weights under the same official protocols, reports 4.22 with 95.7/90.9/86.0/78.8/70.5, so the mean is 0.21 lower, the one-to-four-step rates are 1.4/1.7/2.5/5.6 points lower and the five-step rate 8.3 points lower. The +IDR row at 4.44 is a modified model and cannot verify the original; CALVIN-MAX's 720-step comparator 4.22 and its 360-step 4.099/4.1032 are recorded as different-cap context. Same day: added repository issue #79 as corroborating context, a reporter's own-GPU test of the released ABC_D weights at 4.32 with no chain count, step cap or log; the reporter's 1.97 retrain is a separate experiment and stays out of the verdict.

## 2026-12-25 (robot-learning Landmarks, batch 1)
- CL-0057: RLinf pi0.5 SFT on CALVIN ABC to D, untested. Documentation reports 3.838 for the SFT configuration; the outside 360-step run gives 3.734 over 1,000 chains (seed 0, H=Q=5), and a 480-step file requested 300 chains but holds 131 outcomes, exactly the first-300 chains not already 5/5 at 360. Matched 131 go from 1.9847 to 2.2672 (12 improve, 119 tie, 0 worsen), and carrying forward the 169 perfect chains reconstructs 3.8067 at 480 vs 3.6833 at 360 on the first 300. Reconstruction, not a rerun, and short of 3.838; Flow SDE and Noise variants excluded. Same day: the documentation's per-step rates were verified from the rendered page (0.927/0.843/0.767/0.688/0.613) and added, with the outside run 0.104 lower on the mean and 0.2 to 2.8 points lower per step.

## 2026-12-24 (robot-learning Landmarks, batch 3)
- CL-0056: UniVLA on CALVIN ABC to D, separate from its LIBERO entry, replicated at the released-checkpoint level. Paper v3 Table A-II gives 3.80 with 95.5/85.8/75.4/66.9/56.5; the outside run measures 3.729 with 95.2/84.3/74.6/64.2/54.6 over 1,000 chains, seed 0, H=Q=12. Artifact pinned: the adapter's command names /content/ckpt/univla-7b-224-sft-calvin, the single official release, which holds one model (four shards plus index) and its action_decoder.pt. Query-keyed RNG and SDPA instead of FlashAttention 2 are recorded as protocol differences, and the model card's seed-7 example is not treated as the paper's seed.

## 2026-12-24 (robot-learning Landmarks, batch 2)
- CL-0055: MoDE on CALVIN ABC to D, scoped to the released MoDE_CALVIN_ABC_1 checkpoint, replicated at the released-checkpoint level. The published calvin_eval.log gives 4.054 with 96.6/90.3/82.8/72.2/63.5; CALVIN-MAX measures 4.048 over 1,000 clean chains at 360 steps, seed 0, H=Q=10, rates 96.7/89.8/81.7/72.5/64.1, loading the same directory on port 6101. Protocol closely matched, not identical: query-keyed noise seeding. The 4.01 +/- 0.04 aggregate and the Lite runs are kept out.

## 2026-12-24 (robot-learning Landmarks, batch 1)
- CL-0054: FLOWER with pretraining on CALVIN ABC to D, 4.53 +/- 0.04 and 99.4/95.8/90.7/84.9/77.8, replicated at the released-checkpoint level. CALVIN-MAX measures 4.531 over 1,000 clean chains at 360 steps with seed 0 and H=Q=10, rates 99.5/96.7/92.3/85.7/78.9. Artifact pinned: the outside setup downloads mbreuss/flower_calvin_abc, its adapter loads that model.safetensors, and the model metadata names mbreuss/flower_vla_pret as the fine-tune base. One deliberate difference recorded: query-seeded noise instead of the reference global RNG. The non-PrT 4.54 row and ABCD to D rows are kept out. Copy fix: the no-pretraining row on the project page is 4.44 +/- 0.04 and the README's different no-pretraining row at 4.54 +/- 0.02 is named separately; the outside mean is described as matching at the authors' precision rather than 0.001 higher, and the protocol as closely matched rather than identical.

## 2026-12-23 (robot-learning Landmarks, batch 2)
- CL-0053: Seer-Large on CALVIN ABC to D, repository 4.30, untested. The official evaluation log grounds the repository number: it loads the fine-tuned 12.pth and reports 4.299 with 95.9/91.3/86.4/80.8/75.5. The outside CALVIN-MAX run measures 4.274 over 1,000 chains at 360 steps (seed 0, H=Q=1, rates 96.1/91.7/86.4/79.9/73.3) but its summary names no checkpoint and the adapter takes the path as an argument, so the artifact match is unresolved and the entry is not called replicated. The paper's 4.28 top-three average is kept separate.

## 2026-12-23 (robot-learning Landmarks, batch 1)
- CL-0052: 3D Diffuser Actor on CALVIN ABC to D, leaderboard 3.27 average over 1,000 chains, untested as a step-budget case. CALVIN-MAX measures 1.928 on 1,000 clean chains at a 360-step cap and 3.62 on only the first 100 chains at the native 1,200 steps (standard error about 0.15). Neither is a like-for-like check: the first changes the cap, the second the chain subset, and there is no 100-chain 360-step result to separate the two, so 1.928 is not called a failure to reproduce and 3.62 is not called a reproduction. The adapter uses the older history-based checkpoint with per-query seeding, and the leaderboard does not pin its checkpoint file. Wording fix: the entry no longer says the outside figures differ because of the cap and subset changes; it says the two runs differ in both, so neither isolates either effect. Source update the same day: the public per-chain archive shows the 360-step run at 1.928 over 1,000 chains (first 100 averaging 1.80) and the 1,200-step run at 3.4318 over the 88 outcomes present though 100 were requested; joined on the 88 shared chains the means are 1.3636 and 3.4318 with 59 improve, 29 tie, 0 worsen, same seed 0 and H=Q=19. The entry states that limited comparison, keeps the paper's 3.62 separate from the archive's 88, and now records that the 12 absent chains are all 5/5 at 360 steps so 302 successes over 88 plus 12 perfect scores reconstruct 3.62 over 100, described as a reconstruction rather than a protocol note.

## 2026-12-22 (robot-learning Landmarks, batch 1)
- CL-0051: GR-1 on CALVIN ABC to D, 3.06 average chain and 85.4/71.2/59.6/49.7/40.1 per-instruction rates, replicated at the released-checkpoint evaluation level. An outside reproduction thread posts 3.256 average with 88.0/75.2/63.9/54.5/44.0 and notes a calvin_env turn_off_led fix, which the reporter guesses explains the gap; no paired run, so it stays context. CALVIN-MAX, a single-author paper by Sajjad Pakdamansavoji with no overlap against the GR-1 authors, reports 3.20 clean chain for the same checkpoint with reference inference and the 360-step limit, and is now a second independent source; only its clean mean is used. ABCD to D (4.21 paper, 4.302 issue) kept out. Wording fix: the landmark note no longer attributes the gap to the environment revision, and the per-step uplift is stated as 2.6 to 4.8 points.

## 2026-12-21 (robot-learning Landmarks, batch 1)
- CL-0050: RoboFlamingo on CALVIN ABC to D (language-annotated), 2.48 average chain length and 82.4/61.9/46.6/33.1/23.5 per-instruction rates, replicated at the released-checkpoint evaluation level. An outside reporter re-ran the published ABC_D MPT-Dolly 3B checkpoint and logged 2.538 average chain and 83.4/64.2/48.9/34.1/23.2, one run with no pinned evaluator revision; the collaborator reply about device randomness is context, not a measured cause. The ABCD to D model (paper score 4.09) is a different split and is kept out. Evidence upgrade the same week: CALVIN-MAX Table S6 re-evaluated the same ABC_D mpt_dolly_3b_4 checkpoint at 2.481 mean chain over 1,000 chains at 360 steps against the published 2.48, and its adapter script targets that same file, so it is now a second independent attempt.

## 2026-12-20 (language-model Landmarks, batch 1)
- CL-0049: Pythia-160M zero-shot LAMBADA (OpenAI) 0.328 +/- 0.007 at step143000, untested. The paper's number matches the repository's archived log for the same step (0.3284 accuracy, 38.06 perplexity, hf-causal on the Hugging Face checkpoint). Two outside runs in issue #118 fail to measure the artifact cleanly: lit-gpt on a Neox-converted checkpoint gives 0.121, and a later hf-auto run on the Hugging Face revision gives 0.0928 at step143000 with perplexity NaN (screenshot, comment 1899443551, task version Yaml against the log's 0). Both are recorded as related evidence. The repository warns its logs came from an unpinned harness commit. Entry updated the same day to add the second outside run.

## 2026-12-19 (language-model Landmarks, batch 2)
- CL-0048: Megatron-LM 8.3B zero-shot WikiText-103 test perplexity 10.81 against a previous state of the art of 15.79, untested. Table 3 also gives LAMBADA 66.51% against 63.24%. The paper calls the perplexity properly adjusted, and its validation perplexity for the same model is a separate 9.27. The 8.3B weights were never released and the public NVIDIA repository is the training framework, so there is nothing outside the original run to measure it with.

## 2026-12-19 (language-model Landmarks, batch 1)
- CL-0047: InstructGPT 1.3B PPO-ptx preferred to 175B GPT-3 on the study's held-out API prompts, untested. Scoped to that comparison: Figure 1 reports every model against a shared 175B SFT baseline rather than a direct 1.3B-versus-175B win rate, and the 85 +/-3% and 71 +/-4% figures are for the 175B InstructGPT. The public release holds the model card, benchmark samples and labeling instructions, not the matched pair or the API evaluation set, and the one outside reproduction repository trains GPT-2 with no result for this comparison. No independent attempt found.

## 2026-12-18 (language-model Landmarks, batch 11)
- CL-0046: chain-of-thought prompting with PaLM 540B on GSM8K (17.9% standard, 56.9% chain of thought, 39.0 points), untested. Numbers read from Table 1 and Table 2 of the arXiv extended version; the 58.6% cell is chain of thought plus an external calculator and is kept separate. Table 2 records the scale dependence (8B 4.9 to 4.1, 62B 9.6 to 29.9, 540B 17.9 to 56.9), so the entry describes differing gains across sizes rather than a threshold. No outside run on PaLM 540B exists to compare with.

## 2026-12-18 (language-model Landmarks, batch 10)
- CL-0045: XLNet-Large SQuAD 2.0 development (87.9 exact match / 90.6 F1), untested. The authors' own released tpu_squad_large.sh is documented in their README as giving about 88.6 F1 as a median of several runs, roughly 2 points below the table. The one outside rerun found is a fork that freezes layers 1 to 11, replaces the output head and changes precision, batch size and sequence length, so it is recorded as related evidence and counts neither for nor against the reported pair. No comparable outside attempt was found.

## 2026-12-18 (language-model Landmarks, batch 9)
- CL-0044: DeBERTa Large MNLI development accuracy (91.1 matched / 91.1 mismatched), replicated at the released-checkpoint fine-tuning level. An independent PaddlePaddle port of the official deberta-large checkpoint reports 91.2/91.1, and its linked log shows the best saved checkpoint at iteration 9,000 (0.912/0.911) rather than the 91.2/91.0 excerpt printed in the README. The fine-tuning recipe differs from the official mnli.sh (2 epochs at 3e-6, sequence length 128, dropout 0.1 versus 3 epochs at 1e-5, 256, 0.2), one run, seed 42, target score stated in the port's README. The release card's separate 91.3/91.1 row and the v2-XLarge row are kept out of the comparison.

## 2026-12-17 (language-model Landmarks, batch 8)
- CL-0043: ALBERT Large v2 SST-2 development accuracy, replicated at the released-model fine-tuning level (95.07% vs 94.9%); v1 and test-set scores are excluded.

## 2026-12-16 (language-model Landmarks, batch 7)
- CL-0041: ELECTRA-Small-OWT on eight GLUE development tasks, partially replicated. Recomputed 78.79 vs 80.36 from the printed task rows; RTE and CoLA account for the largest shortfalls. The follow-up table gives a different average, 79.2.
- CL-0042: GPT-J 6B zero-shot raw HellaSwag accuracy in the GPT-NeoX paper, not reproduced. The outside run measured 49.54% against the paper's 51.8%; its 66.25% length-normalized result is a different metric.

## 2026-12-15 (language-model Landmarks, batch 6)
- CL-0040: T5-Base SQuAD validation (85.44 exact match / 92.08 F1), not reproduced in the documented independent fine-tune (79.054 / 86.895). The split matches; the paper's full fine-tuning protocol is not verified to match.

## 2026-12-15 (language-model Landmarks, batch 5)
- CL-0039: RoBERTa Large matched MNLI development accuracy (90.2%), replicated at the released-checkpoint evaluation level. Two outside evaluations report 90.59% and 90.60%; neither repeats the paper's five fine-tuning runs.

## 2026-12-14 (language-model Landmarks, batch 4)
- CL-0037: word2vec Skip-gram architecture-ordering claims (Table 3/4), partially replicated. The GloVe team's own word2vec retraining reproduces both orderings at larger scale; exact numbers untested on the non-public original corpora; Levy et al. scope the size of the predict-over-count advantage.
- CL-0038: GloVe 300d/42B at 75.0% total on the Google analogy task, partially replicated. Independent GluonNLP evaluation of the released vectors matches syntactic (0.702 vs 69.3) but lands ~7 points lower on semantic under a filtered protocol; the superiority-over-word2vec ordering is not supported under matched hyperparameters.

## 2026-12-14 (language-model Landmarks, batch 3)
- CL-0035: LoRA on GPT-2 Medium, E2E NLG (70.4 BLEU, 0.35M trainable parameters), partially replicated. Two independent course-team re-implementations support the LoRA-beats-full-fine-tuning ordering at the tiny budget but land at 65.8 and 67.3 BLEU, below the reported 70.4.
- CL-0036: LLaMA 7B zero-shot HellaSwag (76.1) and ARC-Challenge (47.6), partially replicated. OpenLM Research's same-weights harness rerun lands at 73 and 41 acc_norm; OpenLLaMA v1 kept adjacent as a changed-recipe result. Cause of the ARC-Challenge gap unresolved and not inferred.

## 2026-12-14 (language-model Landmarks, batch 2)
- CL-0033: original GPT-3 175B reports 86.4% on 15-shot LAMBADA; untested, with API and alternative-model comparisons explicitly kept adjacent.
- CL-0034: the independent Chinchilla Approach 3 refit did not recover the published allocation exponents; the broader near-equal scaling finding is outside the numeric-fit verdict.

## 2026-12-13 (language-model Landmarks, batch 1)
- CL-0030: Transformer base, 27.5 vs 27.3 BLEU on English-to-German newstest2014, replicated for the base result only.
- CL-0031: BERT Base, replicated on MNLI-m and SST-2 development accuracy in the static-mask reimplementation.
- CL-0032: GPT-2 1.5B, LAMBADA perplexity not reproduced by the documented released-weight reruns; historical preprocessing and evaluator parity unverified.
- Updated the site and roadmap to cover foundational language-model research alongside robotics.

## 2026-12-13
- Added CL-0029 (CALVIN MCIL static-RGB baseline D->D, not reproduced, Landmark): a 2024 Tampere bachelor's thesis reran the released env-D checkpoint at MTLC 41.3% (paper 53.9%) and mean chain 0.33 (paper 0.64). Scoped as an independent released-checkpoint rerun that fell short with no pinned code checkout, checkpoint revision or dataset version and identical (non-independent) repeats; the landmark lesson is that such a gap is evidence of a gap, not proof the paper is wrong. mees/calvin issue #32 (legacy single-step evaluator, LED bug, stale indices that maintainers say don't affect the long-horizon evaluator) recorded as adjacent context only; the delta-action leaderboard baseline kept as a separate variant. Also noted: the paper's Fig. 8 header counts 34 MTLC tasks, the leaderboard 32.

## 2026-12-12
- Added CL-0028 (3D Diffuser Actor, partially replicated, scoped to a released-checkpoint rerun on 3 of 18 RLBench tasks): OpenRAL ran the authors' checkpoint verbatim at 88/96/76 (mean 86.67%) on open drawer / meat off grill / close jar. The card's "in line with the paper's ~0.81 average" compares a 3-task subset mean with the paper's 18-task mean (81.3%); against the paper's per-task scores for the same three tasks (89.6/96.8/96.0, mean 94.13%) the like-task difference is -7.47 pp, concentrated in close jar (-20.0 pp). Episode/variation match unverified (task.reset() sampling, variation 0, no dataset or trace ID); authors' wxyz-vs-xyzw quaternion note recorded as an artifact caveat. Independence check: no overlap found between OpenRAL and the paper's CMU/katefgroup authors.

## 2026-12-11 (evening)
- Added CL-0027 (MolmoBot H=1 PnP Into (F) 57.7%, untested): the only rerun is AI2's own harness (57.0% on 200 procthor-objaverse episodes), so same-org adjacent evidence only. Entry flags the harness doc's citation errors (paper figure is Table 1, MolmoBot (H=1) row, PnP Into (F) column, not "Table 6 / F=2") and its load-bearing config-pin finding (0/11 with the wrong eval config). Later the same day: labeled the paper's 64.1 Table 1 average as computed with oracle (ever-satisfied) success for the three pick-and-place columns (with end-of-episode full success it would be 60.84), so it is not read as the same metric as the 57.7% full-success figure.

## 2026-12-11
- Added CL-0026 (PerAct on 18 RLBench tasks, partially replicated, Landmark): paper Table 1 mean 42.67% (recomputed 768/18 from the 100-demo column); MINT-SJTU RoboScope Kit reran the released 600k checkpoint eight times per side at 40.72% (Kit) vs 40.19% (native eval.py, +0.53 pp, p=0.48), with ~14% run-to-run outcome disagreement. The entry records the provenance of the widely cited 49.4% (RVT's five-repeat evaluation of the released final model, author-overlapping, adjacent) and the README caveat that the released checkpoint is the last, not necessarily the best.

## 2026-12-10 (evening)
- Added CL-0024 (RoboDojo benchmark pi0.5, replicated): paper Table 1 reports 11.41 score / 6.91% success overall; the allenai harness ran the official leaderboard checkpoint (seed 0) at 10.79 / 6.79% following the published protocol. Added CL-0025 (RoboMME pi0.5 no-memory baseline, replicated, scoped to the counting suite): harness measured 25.5% vs the paper Table 3 per-task mean of 28.78%; flags that the harness doc's quoted 22.72% counting figure does not match the paper's per-task numbers, so the entry compares per-task against the paper. Both from new allenai reproduction docs (behavior1k also reviewed: trained-VLA reproduction not attempted, so no entry).

## 2026-12-10 (CL-0025 wording narrowed after audit)
- CL-0025 verdict unchanged (replicated, counting suite only) but three pieces of wording narrowed: the per-task ordering reversal is now stated (paper: PickXTimes 42.89 > SwingXTimes 35.56; rerun: SwingXTimes 40.0 > PickXTimes 36.0, with BinFill and StopCube unchanged in third and fourth); the 25.5 vs 28.78 comparison is now descriptive rather than "within the noise" (the harness significance calc uses its disputed 22.72 comparator, and one seed does not establish seed variance); the run count behind the paper's Table 3 averages is now stated as uncertain (generic protocol says nine runs, the prior-methods paragraph covering this baseline says three, the harness says nine).

## 2026-12-10
- Added CL-0023 (Transporter Networks on Ravens, partially_replicated, Landmark): the paper reports 100.0 on block-insertion and 56.2 on stack-block-pyramid at 100 demos (partial-credit metric, 100 unseen test runs). An independent PyTorch port matched insertion (100.0) and scored 91.8 on pyramid with the comparable partial-credit metric; its binary pyramid completion (85.0) is a different metric and is excluded from the comparison, which is the entry's teaching point. A TU Delft rerun on a different task (kits, 0.22 at 1k steps vs 0.79 at 40k) is adjacent evidence of training-budget sensitivity.

## 2026-12-09 (audit update)
- Audit wording fixes: CL-0020 claim now carries the Fig. 5 values as digitized in the harness report (soft RTC .922/.893/.843/.747/.618, naive .915/.753/.708/.584/.493) instead of the rerun values, states the sync/live pass counts (17/20, 18/20, 19/20) and notes the live arm is a 10 Hz wall-clock simulation with injected latency, not physical-robot validation. CL-0002 now separates the 100/100 LIBERO Object run (bridge integration time) from the 10/10 re-validation at the v0.6.0 pin. CL-0017 now says the checkpoint fails to load without the tokenizer_model_id override, with the 0/10 and 0/20 rollout results stated separately.

## 2026-12-09 (update)
- Routed the allenai harness Pi0.5 result into CL-0002: lerobot/pi05_libero_finetuned measured 100/100 on LIBERO Object (100 episodes, seed 7, v0.6.0 pin) vs 99.0 in LeRobot's docs; one suite only, noted as such. CL-0002 now has two independent sources.

## 2026-12-09 (correction)
- Corrected CL-0022 (RT-1) after audit: the paper's 97% result is on more than 200 evaluated seen instructions (Sec. 6.2, Table 2), not the 700+ training instructions, which describe dataset breadth. Headline, claim, summary and landmark note updated; unseen-instruction result (76% on 21) stated separately and the baseline improvements unbundled. Status stays untested, still Landmark. Spot-checked the other five Dec 9 entries against primary sources: CL-0018 now flags that the harness doc cites 42.7% and 59.6% as the reported SimplerEnv Qwen3-OFT score in different places; CL-0021 now notes the per-task reported SimplerEnv scores on the checkpoint card (Carrot diverges -32 pp under a -6 pp average); CL-0020 attributes its Fig. 5 values to the harness digitization. CL-0017 and CL-0019 verified as written.

## 2026-12-09
- Batch of six entries from the allenai vla-evaluation-harness reproduction docs and the landmark rotation: CL-0017 (FastWAM LeRobot checkpoint on LIBERO-10, not_reproduced: the harness scored the released checkpoint 0/20 with the documented lerobot-eval command at the v0.6.0 pin, an upstream tokenizer defect), CL-0018 (StarVLA LIBERO/SimplerEnv, partially_replicated: three of four variant-benchmark pairs reproduced, Qwen3-OFT on SimplerEnv 20.8% vs 42.7% traced to the environment), CL-0019 (Cosmos Policy RoboCasa, replicated within CI), CL-0020 (Real-Time Chunking on Kinetix, replicated: official eval matched Fig. 5 and live-vs-sync validated), CL-0021 (DB-CogACT, partially_replicated: LIBERO and CALVIN reproduced, SimplerEnv about 6 pp under), CL-0022 (RT-1, untested, added to the Landmark collection). CL-0005 and CL-0009 (Octo) also tagged Landmark. Counts: 22 entries, 18 independently tested, 4 untested.

## 2026-12-08 (update)
- Landmark collection is now shareable: static page claims/landmark.html (in the sitemap, linked from the homepage) and the homepage filter accepts ?collection=landmark. Reworded the CL-0007 note to stay within the tested Push-T harness and the CL-0008 note to say no comparable independent rerun was found.


## 2026-12-08
- Added a Landmark collection: optional `collection` and `landmark_note` fields (validated), a Landmark pill, a collection filter on the homepage with a short intro, and notes on static pages. Seeded with CL-0006 (ACT), CL-0007 (Diffusion Policy) and CL-0008 (RT-2, untested, as a contrast). The collection is separate from evidence status; no status changed.


## 2026-12-07
- Added CL-0016 (VLA-JEPA LIBERO, partially_replicated, tentative): project page reports 97.2% average; an independent evaluation of the released checkpoint reported about 96.6% and a retrain about 95.7%. The LeRobot docs table (96 successes of 100 beside 93.0% on LIBERO-10) is internally inconsistent, so the allenai 96% Long result is listed as adjacent and no 96 vs 93 comparison is made. Sixth sweep entry.


## 2026-12-06
- Added CL-0015 (UniVLA LIBERO, untested): paper and README report 95.2% average; no comparable independent evaluation found (searched the issue tracker and the allenai harness reports). Adjacent issues #26, #7 and #54 listed with their limits. Fifth entry from the awesome-list paper sweep.


## 2026-12-05 (update)
- Updated CL-0004 (OpenVLA-OFT) with the allenai vla-evaluation-harness reproduction report: the joint checkpoint's 96.8% claim reproduced at 96.7% over 2000 episodes (LIBERO-Plus 68.5% vs 67.9%), while the released per-suite checkpoints scored far lower on Goal/Long in their runs; the report's quaternion antipodal-normalization finding explains part of the spread in community results. Status stays partially_replicated. (Audit dedupe: OpenVLA-OFT is CL-0004, not a new entry.)

## 2026-12-05
- Added CL-0014 (X-VLA LIBERO, replicated): the paper reports 98.1% average on LIBERO; the allenai vla-evaluation-harness reproduced the official checkpoint at 97.4% over 2000 episodes with a clean 18-item pipeline audit, and also reproduced CALVIN (4.30 vs 4.43), SimplerEnv WidowX (94.8 vs 95.8) and RoboTwin Easy (67.2 vs 67.15 for the checkpoint). Documents the SimplerEnv Google Robot paper-vs-repo discrepancy and the controller-states pitfall (~42% if misused). Fourth entry from the awesome-list paper sweep.


## 2026-12-04 (correction)
- Revised CL-0013 (CogACT) wording after review: the independent evaluator published one measured result (38.89% vs 50.9% on Open Top Drawer and Place Apple); the other seven tasks were described qualitatively as good without published scores. The entry no longer states that seven tasks or the 74.8% average were reproduced; the status stays tentatively partially_replicated with qualitative support, and says so.

## 2026-12-04
- Added CL-0013 (CogACT SIMPLER, partially_replicated): the paper reports 74.8% average on SIMPLER Google Robot Visual Matching; an independent run (microsoft/CogACT issue #48) reproduced 7 of 8 task scores, with Open Top Drawer and Place Apple at 38.9% vs 50.9% reported. The authors re-verified 50.9% and agreed 39% is unusually low; the issue is open. Tentative status resting on a single community run. Third entry from the awesome-list paper sweep.


## 2026-12-03 (correction)
- Revised CL-0011 (SmolVLA) after review: the paper's Table 2 numbers come from models trained from scratch (VLM-only init), while the released smolvla_libero checkpoint is a different model with no published reference score (per the allenai vla-evaluation-harness reproduction report). The entry now distinguishes the paper claim from checkpoint evaluations; the allenai 85.4%/30.0% ablation, zuoxingdong's 81.5% and issue #3264 are re-labeled adjacent (they test the released checkpoint, not the paper's model). Status stays partially_replicated, now resting explicitly on the community-grade from-scratch attempts (#2354, #1369).

## 2026-12-03
- Added CL-0012 (GR00T N1 LIBERO, replicated): NVIDIA's Isaac-GR00T LIBERO README reports about 97.0% average; an independent fine-tune reproduction reached 97.8% (tj-chen-1209/Libero_GR00T, 782/800 episodes) and the allenai vla-evaluation-harness measured the official N1.7 Object checkpoint at 99.0% vs 98.45 reported. LeRobot-integration failures (#3228, #3633) noted as adjacent, different version/stack.
- Updated CL-0011 (SmolVLA): added the allenai harness's 500-episode LIBERO Spatial evaluation (85.4% with paper-matched settings vs 90 reported; shipped checkpoint defaults score 30.0% on the same states, isolating eval config as the main driver of low community scores). Status stays partially_replicated; summary and setup notes revised.


## 2026-12-02 (second entry)
- Added CL-0011 (SmolVLA LIBERO, partially_replicated): the paper's Table 2 reports 87.3% average for the 0.45B model, but multiple independent evaluations of the official checkpoint land 5-15 points lower (best-tuned Spatial 81.5 vs 90; LIBERO-Long 38-56 vs 71), with two documented eval-protocol issues (#2850, #4390) affecting comparability. Second entry from the awesome-list paper sweep.


## 2026-12-02
- Added CL-0010 (openpi Pi0.5 LIBERO checkpoint, replicated): the openpi README reports 96.85% average, and an independent reproduction (Jinfeng50/openpi-libero-reproduction, 500 episodes per suite, seed 7) measured 96.60%, with a matching 96.35% from its own fine-tuning run. First entry from the awesome-list paper sweep. Also: the homepage now links the claims index visibly from the header, and OPERATIONS documents that the sitemap is published but not auto-submitted.


## 2026-12-01
- Discoverability package. Every claim now has a static, crawlable page at claims/CL-000N.html (full claim, status, grouped evidence and checks as plain HTML, with canonical URL, Open Graph and JSON-LD), plus a static claims index. Feeds now link the static pages. Added sitemap.xml, robots.txt and llms.txt; Open Graph/Twitter/JSON-LD metadata on the home page and a noscript path to the static pages. README gained a "Claims covered" section (auto-synced by build.py), model and benchmark keywords, and badges. Repo description, homepage and topics set on GitHub.


## 2026-11-30 (link check hardening)
- check_links.py now retries each failing URL (3 attempts, 3s apart) and classifies failures as confirmed dead (repeated 404/410), transient (429/5xx/timeout) or other. The weekly workflow opens an issue only for confirmed dead links, writes transient findings to the run summary instead, and closes stale auto-filed link issues once all links resolve.


## 2026-11-30
- Added CL-0009 (Octo fine-tuning to new setups, partially replicated), from the Octo paper's fine-tuning claim, the RoboXim TU Darmstadt thesis (Octo-Small fine-tuned to a new Unity sim, over 90% success by 10k steps) and octo-models/octo issue #157 (mixed custom-sim fine-tune). CL-0005 gained the same thesis as adjacent evidence: it ran the released Octo checkpoint zero-shot in a new environment and saw no meaningful behavior, on tasks and a robot that differ from the paper's setups.


## 2026-11-29 (CL-0008 fix)
- CL-0008: split the 62% vs 32% emergent-skill comparison from the roughly 6,000 evaluation trajectories, which the paper describes as its total across conditions, not that comparison's sample.


## 2026-11-29 (entry)
- Added CL-0008 (RT-2 emergent-skill generalization 62% vs 32%, untested). The weights were never released and the protocol ran on Google's robots, so the figure is single-team evidence; the OpenVLA paper's alpha-API evaluation of RT-2-X is listed as adjacent (different tasks, shared author, model owners' API).

## 2026-11-29
- Site: each claim's evidence is now grouped into "Independent attempts" and "Related evidence"; claims with no independent attempt (CL-0005) say so explicitly. The task, setup and author-overlap notes moved behind a details toggle.


## 2026-11-28
- Added CL-0007 (Diffusion Policy Push-T state CNN, partially replicated), sourced from the paper's official experiment logs (0.946 max test mean score) and the independent LeRobot port (0.955 avg max overlap, 65.4% strict success; original-code model in the same harness 0.957 / 64.2%). The summary states the setup differences: 3-run best-checkpoint aggregation vs a single-seed 175k-step checkpoint.

## 2026-11-27 (night)
- Removed the page-view counter wording and code from the site; traffic is read from GitHub traffic stats only. Earlier changelog wording on approval was changed to plain factual terms.

## 2026-11-27 (later)
- Added CL-0006 (ACT sim Cube Transfer and Bimanual Insertion, human demonstrations, partially replicated), sourced from the ACT paper Table I, the LeRobot model card, and lerobot issues #2605 and #4168. The summary says the runs are not like-for-like.

## 2026-11-27
- POLICY.md: every status needs a primary claim source; replicated, partially_replicated and not_reproduced need independent comparable-attempt evidence; untested lists scope and adjacent evidence only. Before any status, task/benchmark match, setup and author overlap are recorded.
- Evidence items now carry a role (independent_attempt or adjacent) and claims carry a checks block. validate.py enforces both in CI and prints tracked vs independently tested counts.

## 2026-11-26
- CL-0005 (Octo): reclassified from partially replicated to untested. SIMPLER shares authors with Octo (Pertsch, Mees, Walke, Levine, Finn, Vuong, Xiao on both papers) and evaluates different tasks in paired sim/real experiments, so it is not an independent rerun; the entry now says no independent reproduction of the exact three-setup comparison was found. Status pill, feeds and badge regenerated.
- Page-view counter removed: the site no longer makes any count request, and the footer, README, roadmap and operations notes now say there is no on-site analytics.
- Added CL-0005 (Octo zero-shot multi-robot claim, partially replicated), sourced from the Octo paper, the SIMPLER real-to-sim evaluation of the released checkpoints, and octo-models/octo issues #151 and #157.
- Repository deleted and recreated to retire old commit URLs that exposed a personal name. Git history, file contents, site URL, feeds and badges are unchanged.
- Added a cookieless page-view counter (Abacus, no account, no cookies). Disclosed in the site footer and README; the count is public. Disclosure wording corrected the same day: the counter request goes to a third party that sees the visitor's IP address for rate limiting, and its log retention is unverified.

## 2026-11-24
- v1 published: site, schema, policy, correction form, weekly link check.
- Added CL-0001 (OpenVLA LIBERO, partially replicated), CL-0002 (LeRobot Pi0.5 LIBERO, replicated), CL-0003 (LeRobot Pi0 LIBERO, not reproduced).
- Added RSS (`feed.xml`), JSON Feed (`feed.json`) and per-claim status badges.

## 2026-11-24 (later)
- Added docs/ROADMAP.md.

## 2026-11-25
- CL-0003: added a second observation (lerobot #2156, LIBERO-Goal only, setting-dependent), marked the four-suite target as unverified because no primary score table for this checkpoint was found, and kept the status as not reproduced with clearer limits.
- CL-0002: reworded to say one evaluator reported 96.75% against the documented 97.5% (a near match), not that one run confirms the recipe.
- README: attribution changed to studio-glhf.

## 2026-11-25 (evening)
- Added CL-0004 (OpenVLA-OFT LIBERO, partially replicated), sourced from the authors' LIBERO.md, a LeRobot port's evaluation, and issues #128 and #150.
- History rewritten to remove a personal name from early README versions (approved by the owner).
