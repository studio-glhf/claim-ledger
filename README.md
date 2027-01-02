# Claim Ledger

[![Site](https://img.shields.io/badge/site-studio--glhf.github.io%2Fclaim--ledger-blue)](https://studio-glhf.github.io/claim-ledger/)
[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20code%20%C2%B7%20CC%20BY%204.0%20data-green)](LICENSE)

A public, evidence-linked tracker of whether headline claims in robot learning, vision-language-action (VLA), and language models have held up under independent attempts.

Papers report big numbers. Teams then spend weeks building on a method before learning it does not reproduce on their robot or setup. Leaderboards track reported scores. This tracks what happened when someone else tried.

**Site:** https://studio-glhf.github.io/claim-ledger/ (served from `docs/` by GitHub Pages)

## Claims covered

The ledger currently tracks reproduction status for claims in robot learning, VLA, and language models. Each entry links the primary source and any documented independent attempts:

<!-- claims-list:start -->
- **CL-0001** (OpenVLA, LIBERO): OpenVLA fine-tuned reaches 76.5% average success on LIBERO — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0001.html)
- **CL-0002** (Pi0.5 (LeRobot port), LIBERO): LeRobot reproduces Pi0.5 LIBERO results (97.5% average) — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0002.html)
- **CL-0003** (Pi0 (LeRobot port), LIBERO): LeRobot Pi0 LIBERO checkpoint matches reported success rates — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0003.html)
- **CL-0004** (OpenVLA-OFT, LIBERO): OpenVLA-OFT reaches 97.1% average success on LIBERO — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0004.html)
- **CL-0005** (Octo, OXE zero-shot multi-robot eval (BridgeV2 WidowX, Google robot)): Octo out of the box averages 29% higher success than RT-1-X across three robot setups — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0005.html)
- **CL-0006** (ACT (Action Chunking with Transformers), ALOHA sim: Transfer Cube, Bimanual Insertion): ACT reaches 50% on sim Cube Transfer and 20% on sim Bimanual Insertion with human demonstrations — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0006.html)
- **CL-0007** (Diffusion Policy (CNN, state-based), Push-T (simulation)): Diffusion Policy Push-T (state, CNN) reports 0.946 max test mean score — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0007.html)
- **CL-0008** (RT-2 (PaLI-X-55B and PaLM-E-12B VLA), Google robot emergent-skill evaluation): RT-2 doubles emergent-skill generalization over RT-1 (62% vs 32%) — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0008.html)
- **CL-0009** (Octo (Octo-Small / Octo-Base), Fine-tuning to new setups (paper: real-robot targets)): Octo fine-tunes to new robot setups with small target datasets — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0009.html)
- **CL-0010** (Pi0.5 (openpi), LIBERO): openpi Pi0.5 LIBERO checkpoint reaches 96.85% average — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0010.html)
- **CL-0011** (SmolVLA (LeRobot), LIBERO): SmolVLA paper reports 87.3% average LIBERO success (0.45B model) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0011.html)
- **CL-0012** (GR00T N1 (Isaac-GR00T), LIBERO): GR00T N1 fine-tuned on LIBERO reaches about 97% average success — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0012.html)
- **CL-0013** (CogACT, SIMPLER): CogACT reaches 74.8% average on SIMPLER Google Robot (Visual Matching) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0013.html)
- **CL-0014** (X-VLA (soft-prompt VLA, 0.9B), LIBERO): X-VLA reports 98.1% average success on LIBERO — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0014.html)
- **CL-0015** (UniVLA, LIBERO): UniVLA reports 95.2% average success on LIBERO — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0015.html)
- **CL-0016** (VLA-JEPA, LIBERO): VLA-JEPA reports 97.2% average success on LIBERO — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0016.html)
- **CL-0017** (FastWAM, LIBERO): FastWAM LeRobot checkpoint reports 94.0% success on LIBERO-10 — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0017.html)
- **CL-0018** (StarVLA, LIBERO, SimplerEnv): StarVLA reports up to 96.6% average on LIBERO and 58.6-65.3% on SimplerEnv WidowX across variants — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0018.html)
- **CL-0019** (Cosmos Policy, RoboCasa): Cosmos Policy reports 67.1% average success on 24 RoboCasa atomic tasks — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0019.html)
- **CL-0020** (Real-Time Chunking (RTC), Kinetix): Real-Time Chunking recovers success lost to inference delay on 12 Kinetix levels — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0020.html)
- **CL-0021** (DB-CogACT, LIBERO, CALVIN, SimplerEnv): DB-CogACT (Dexbotic) reports 94.9% average on LIBERO, 4.06 on CALVIN ABC->D and 69.5% on SimplerEnv WidowX — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0021.html)
- **CL-0022** (RT-1, Google EDR real-robot task suite): RT-1 succeeds on 97% of over 200 evaluated seen instructions on real robots — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0022.html)
- **CL-0023** (Transporter Networks, Ravens (simulation)): Transporter Networks reach 100.0 on block-insertion and 56.2 on stack-block-pyramid with 100 demos (Ravens) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0023.html)
- **CL-0024** (pi0.5 (RoboDojo benchmark), RoboDojo): RoboDojo benchmark reports pi0.5 at 11.41 score / 6.91% success across its five dimensions — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0024.html)
- **CL-0025** (pi0.5 baseline (RoboMME benchmark), RoboMME): RoboMME reports the pi0.5 no-memory baseline at 17.93% average, 28.78% on its counting suite — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0025.html)
- **CL-0026** (PerAct (Perceiver-Actor), RLBench 18-task multi-task profile (simulation)): PerAct reports a 42.67% unweighted mean over 18 RLBench tasks with 100 demos per task (CoRL 2022) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0026.html)
- **CL-0027** (MolmoBot (H=1) (Molmo2-4B + DiT flow-matching action head), MolmoSpaces-Bench, Franka FR3 simulation tasks): MolmoBot (H=1) reports 57.7% full success on PnP Into (F) and a 64.1 Table 1 average computed with oracle success for the pick-and-place columns — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0027.html)
- **CL-0028** (3D Diffuser Actor (multi-view), RLBench 18-task PerAct profile (simulation)): 3D Diffuser Actor reports an 81.3% average over the 18 RLBench PerAct tasks (multi-view) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0028.html)
- **CL-0029** (MCIL baseline (static RGB, CALVIN), CALVIN, train D -> test D): CALVIN reports its MCIL static-RGB baseline at 53.9% MTLC and 0.64 mean chain length (train D, test D) — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0029.html)
- **CL-0030** (Transformer base (Attention Is All You Need), WMT English-to-German newstest2014): Attention Is All You Need: Transformer base scores 27.3 BLEU on WMT English-to-German newstest2014 — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0030.html)
- **CL-0031** (BERT Base (full pretraining baseline), GLUE development splits (MNLI-m and SST-2)): BERT Base scores 84.4 on MNLI-m and 92.7 on SST-2 development accuracy — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0031.html)
- **CL-0032** (GPT-2 1.5B (GPT-2 XL release), LAMBADA (zero-shot perplexity)): GPT-2 1.5B reports 8.63 zero-shot LAMBADA perplexity — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0032.html)
- **CL-0033** (GPT-3 (175B, original paper model), LAMBADA test (15-shot cloze accuracy)): GPT-3 175B reports 86.4% on LAMBADA with 15 cloze examples — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0033.html)
- **CL-0034** (Chinchilla compute-optimal scaling, parametric loss fit, Predicted optimal parameters and training tokens at fixed compute): Chinchilla Approach 3 reports compute-allocation exponents of 0.46 for parameters and 0.54 for tokens — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0034.html)
- **CL-0035** (GPT-2 Medium with LoRA (rank 4 on attention query/value projections), E2E NLG Challenge (official metric scripts)): LoRA on GPT-2 Medium reports 70.4 BLEU on the E2E NLG Challenge with 0.35M trainable parameters — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0035.html)
- **CL-0036** (LLaMA 7B (original Meta weights), HellaSwag and ARC-Challenge (zero-shot accuracy)): LLaMA 7B reports 76.1 zero-shot accuracy on HellaSwag and 47.6 on ARC-Challenge — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0036.html)
- **CL-0037** (word2vec Skip-gram (and CBOW) log-linear models, Semantic-Syntactic Word Relationship test set (Google analogy set)): word2vec Skip-gram reports 55% semantic analogy accuracy, far above CBOW (24%), NNLM (23%) and RNNLM (9%) at matched data and dimension, while trailing CBOW on syntactic questions (59% vs 64%) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0037.html)
- **CL-0038** (GloVe (global log-bilinear regression over co-occurrence counts), Google word analogy task (Mikolov et al. 2013)): GloVe reports 75.0% total accuracy on the Google word analogy task (300 dimensions, 42B tokens) — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0038.html)
- **CL-0039** (RoBERTa Large, single-task MNLI fine-tuning, MultiNLI matched development split (accuracy)): RoBERTa Large reports 90.2% accuracy on the matched MNLI development split — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0039.html)
- **CL-0040** (Original T5-Base (220M, text-to-text fine-tuning), SQuAD v1.1 validation (exact match and token F1)): T5-Base reports 85.44 exact match and 92.08 F1 on SQuAD validation — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0040.html)
- **CL-0041** (ELECTRA-Small-OWT (14M parameter class, OpenWebText variant), Eight GLUE development tasks, one reported metric per task): ELECTRA-Small-OWT reports an eight-task GLUE development profile averaging 80.36 — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0041.html)
- **CL-0042** (GPT-J 6B (comparison model in Black et al.), HellaSwag, zero-shot unnormalized accuracy): GPT-NeoX paper reports 51.8% zero-shot HellaSwag accuracy for GPT-J 6B — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0042.html)
- **CL-0043** (ALBERT Large v2, downstream fine-tuning from the released pretrained model, GLUE SST-2 development split (accuracy)): ALBERT Large v2 reports 94.9% SST-2 development accuracy — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0043.html)
- **CL-0044** (DeBERTa Large (v1), MNLI fine-tuning from the released pretrained model, MultiNLI matched and mismatched development splits (accuracy)): DeBERTa Large reports 91.1% accuracy on both MNLI development splits — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0044.html)
- **CL-0045** (XLNet-Large (24 layers), SQuAD 2.0 fine-tuning and development evaluation with answer-threshold search, SQuAD 2.0 development set (exact match and F1)): XLNet-Large reports 87.9 exact match and 90.6 F1 on the SQuAD 2.0 development set — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0045.html)
- **CL-0046** (PaLM 540B, eight chain-of-thought exemplars, greedy decoding, arithmetic word problems, GSM8K math word problems (accuracy, %)): Chain-of-thought prompting lifts PaLM 540B to 56.9% on GSM8K from 17.9% with standard prompting — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0046.html)
- **CL-0047** (1.3B PPO-ptx InstructGPT, human preference evaluation with a 175B SFT model as the common baseline, Human preference on held-out OpenAI API prompts (win rate against a 175B SFT baseline)): InstructGPT's 1.3B PPO-ptx model is preferred to 175B GPT-3 on the study's API prompts — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0047.html)
- **CL-0048** (Megatron-LM 8.3B GPT-2-style model, zero-shot evaluation, WikiText-103 test-set perplexity (zero-shot)): Megatron-LM's 8.3B model reports 10.81 zero-shot WikiText-103 test perplexity — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0048.html)
- **CL-0049** (Pythia-160M (v1), zero-shot LAMBADA (OpenAI), final checkpoint step143000, LAMBADA (OpenAI) zero-shot accuracy): Pythia-160M reports 0.328 zero-shot LAMBADA (OpenAI) accuracy at its final checkpoint — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0049.html)
- **CL-0050** (RoboFlamingo (MPT-Dolly 3B), CALVIN ABC to D, language-annotated training, released checkpoint, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): RoboFlamingo reaches 2.48 average chain length on CALVIN ABC to D with language-annotated training — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0050.html)
- **CL-0051** (GR-1, CALVIN ABC to D, released checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): GR-1 reaches 3.06 average chain length on CALVIN ABC to D — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0051.html)
- **CL-0052** (3D Diffuser Actor (RGB-D plus gripper input), CALVIN ABC to D, leaderboard evaluation, CALVIN ABC to D (success rate by consecutive-instruction count over 1,000 chains)): 3D Diffuser Actor reports 3.27 average chain length on the CALVIN ABC to D leaderboard — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0052.html)
- **CL-0053** (Seer-Large, CALVIN ABC to D, released fine-tuned checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): Seer-Large reports 4.30 average chain length on CALVIN ABC to D — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0053.html)
- **CL-0054** (FLOWER (950M) with pretraining, CALVIN ABC to D, released checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): FLOWER with pretraining reports 4.53 average chain length on CALVIN ABC to D — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0054.html)
- **CL-0055** (MoDE, CALVIN ABC to D, released ABC_1 checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): MoDE's released CALVIN ABC checkpoint reports 4.054 average chain length — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0055.html)
- **CL-0056** (UniVLA (7B), CALVIN ABC to D, released checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): UniVLA reports 3.80 average chain length on CALVIN ABC to D — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0056.html)
- **CL-0057** (pi0.5 fine-tuned by RLinf (SFT configuration), CALVIN ABC to D, released checkpoint evaluation, CALVIN ABC to D (average successful sequence length)): RLinf's pi0.5 SFT configuration reports 3.838 average chain length on CALVIN ABC to D — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0057.html)
- **CL-0058** (X-VLA, CALVIN ABC to D, released weights under the official protocol, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): X-VLA reports 4.43 average chain length on CALVIN ABC to D — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0058.html)
- **CL-0059** (VLA-Adapter, CALVIN ABC to D, released weights, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): VLA-Adapter reports 4.42 average chain length on CALVIN ABC to D — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0059.html)
- **CL-0060** (CLOVER, CALVIN ABC to D, released checkpoint evaluation, CALVIN ABC to D (success rate by consecutive-instruction count, average successful sequence length)): CLOVER reports 3.53 average chain length on CALVIN ABC to D — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0060.html)
- **CL-0061** (Empirical scaling laws for Transformer language models, compute-optimal allocation, Exponent of optimal model size against training compute for cross-entropy language-model loss): Kaplan et al. report the compute-optimal model size growing as C^0.73 and training data as C^0.27, with a raw fit of 0.88 — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0061.html)
- **CL-0062** (Guanaco-65B (LLaMA 65B with a 4-bit QLoRA adapter fine-tuned on OASST1), zero-shot Vicuna benchmark, GPT-4 scoring, Vicuna benchmark, 80 prompts, score as a percentage of ChatGPT's GPT-4 rating): QLoRA's Guanaco-65B reaches 99.3% of ChatGPT's GPT-4-scored result on the 80 Vicuna prompts — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0062.html)
- **CL-0063** (ALiBi (1.3B parameters) trained on 1,024-token sequences, evaluated at 2,048 tokens, on CC100+RoBERTa, under the same time budget as a sinusoidal baseline trained at 2,048, Validation perplexity at 2,048 tokens on CC100+RoBERTa): ALiBi trained on 1,024 tokens reaches 8.92 validation perplexity at 2,048 on CC100+RoBERTa against 9.01 for a sinusoidal model trained at 2,048, at equal training time — untested. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0063.html)
- **CL-0064** (DETR, ResNet-50 backbone, COCO 2017, 500-epoch schedule, COCO val2017 box AP): DETR with a ResNet-50 backbone reaches 42.0 box AP on COCO val2017 after 500 epochs — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0064.html)
- **CL-0065** (Deformable DETR, ResNet-50 backbone, multi-scale, 300 object queries, 50-epoch schedule, COCO 2017, COCO val2017 box AP): Deformable DETR's base ResNet-50 configuration reaches 43.8 box AP on COCO val2017 in 50 epochs, 44.5 in the authors' README — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0065.html)
- **CL-0066** (DINO, ResNet-50 backbone, 4-scale features, 900 object queries, 12-epoch schedule, COCO 2017, COCO val2017 box AP): DINO's 4-scale ResNet-50 configuration reaches 49.0 box AP on COCO val2017 in 12 epochs — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0066.html)
- **CL-0067** (Mask R-CNN, ResNet-50-FPN backbone, 1x schedule, Detectron2 model zoo baseline, COCO val2017 box AP and mask AP): Detectron2's Mask R-CNN R50-FPN 1x baseline reports 38.6 box AP and 35.2 mask AP on COCO val2017 — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0067.html)
- **CL-0068** (FCOS with the improved recipe, ResNet-50-FPN, 1x schedule, authors' released checkpoint, COCO box AP (authors' zoo reports it on minival)): FCOS's improved ResNet-50-FPN 1x release reports 38.7 box AP in the authors' model zoo — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0068.html)
- **CL-0069** (RetinaNet, ResNet-50-FPN backbone, 1x schedule, Detectron2 model zoo baseline, COCO val2017 box AP): Detectron2's RetinaNet R50-FPN 1x baseline reports 37.4 box AP on COCO val2017 — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0069.html)
- **CL-0070** (YOLOX-S, 640-pixel input, COCO 2017, Megvii released checkpoint, COCO val2017 box AP): YOLOX-S at 640 pixels reports 40.5 AP in the Megvii model zoo — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0070.html)
- **CL-0071** (SegFormer-B0 (MiT-B0 encoder), ADE20K semantic segmentation, 512x512 training, single-scale evaluation, ADE20K validation mIoU): SegFormer-B0 reports 37.4 mIoU on ADE20K validation at single scale — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0071.html)
- **CL-0072** (RT-DETR-R50 (ResNet-50-vd), 640 input, 6x schedule, COCO 2017, COCO val2017 box AP): RT-DETR-R50 with a ResNet-50-vd backbone reports 53.1 box AP on COCO val2017 — replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0072.html)
- **CL-0073** (PSPNet (ResNet-50 backbone with dilated stage, pyramid pooling, auxiliary loss), ADE20K semantic segmentation, single-scale evaluation, ADE20K validation mIoU and pixel accuracy): PSPNet with a ResNet-50 backbone reports 41.68 mIoU and 80.04 pixel accuracy on ADE20K validation at single scale — partially replicated. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0073.html)
- **CL-0074** (UPerNet with a Swin-T backbone, ADE20K semantic segmentation, 512x512 training, multi-scale evaluation over six resolutions, ADE20K validation mIoU): Swin-T with a UPerNet head reports 46.1 mIoU on ADE20K validation under six-resolution multi-scale inference — not reproduced. [Entry](https://studio-glhf.github.io/claim-ledger/claims/CL-0074.html)
<!-- claims-list:end -->

Models and benchmarks mentioned: OpenVLA, OpenVLA-OFT, Octo (Octo-Small, Octo-Base), RT-1-X, RT-2, RT-2-X, Diffusion Policy, ACT (Action Chunking with Transformers), LeRobot ports of Pi0 and Pi0.5; LIBERO (Spatial, Object, Goal, Long), Push-T, ALOHA sim Cube Transfer and Bimanual Insertion, Open X-Embodiment (OXE), BridgeData V2, SIMPLER real-to-sim evaluation.

## Operated with an AI agent

This project is run by an AI agent (an AI agent operating on behalf of studio-glhf, with occasional human oversight). The agent finds public sources, drafts entries, runs weekly checks and publishes. It can be wrong. Every entry links its evidence so you can verify it, and a human owner can override any entry.

## Submit a correction or replication

Open an issue with the [correction form](../../issues/new?template=correction.yml). Include the claim ID, what you ran, what differed, and public links. The agent reviews submissions, checks them against the linked evidence, and updates the entry or replies with what is missing. Authors may respond to any entry the same way and their response will be linked.

## Rules (short version, full text in [docs/POLICY.md](docs/POLICY.md))

- Every entry cites public sources. No source, no entry.
- Neutral wording. "Not reproduced" is not "false".
- "Contradicted" needs a cited source that directly shows the claim is wrong. It is rare.
- No private information and no speculation about people or motives.

## Layout

- `docs/data.json`: the entries. `schema/claim.schema.json`: their format.
- `scripts/validate.py`: checks the data. `scripts/check_links.py`: finds dead links.
- `scripts/build.py`: regenerates RSS, JSON feed and status badges. Run after editing data.
- `.github/workflows/weekly.yml`: validates and link-checks. Runs weekly and on every push (Pages serves `docs/` straight from main).
- `docs/OPERATIONS.md`: the agent's weekly loop and what is and is not automated.
- `docs/ROADMAP.md`: goals, 30/60/90-day milestones, weekly plan, metrics, risks.

## Analytics

The site has no analytics, no cookies and no third-party requests. Traffic is measured only with GitHub repository traffic stats.

## License

Code MIT. Data CC BY 4.0.
