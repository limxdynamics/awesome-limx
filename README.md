<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner_dark_transparent.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner.png">
    <img src="assets/banner.png" alt="Awesome LimX" width="720">
  </picture>
</p>

<p align="center">
  <b>English</b> | <a href="README_cn.md">中文</a> | <a href="README_ja.md">日本語</a> | <a href="README_ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-2f6feb" alt="License: CC0-1.0"></a>
  <a href="https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png"><img src="https://img.shields.io/badge/WeChat-Developer%20Community-07C160?logo=wechat&logoColor=white" alt="WeChat Community"></a>
</p>

> **What have people built with LimX robots?** ETH Zurich has TRON1 walking nimbly across sparse footholds, Shanghai University has a wheeled TRON1 climbing stairs blind, and a developer uses a local vision-language model to direct TRON2 to pick and place in simulation. This list collects 100+ projects around LimX robots and the LimX SDK, most of them with open-source code: papers, code, datasets, tutorials, competition results and company open source. LimX's own releases are on [GitHub](https://github.com/limxdynamics) and [Hugging Face](https://huggingface.co/limxdynamics).

<p align="center">
  <a href="https://limxdynamics.github.io/awesome-limx/"><img src="https://img.shields.io/badge/Browse%20the%20gallery-2f6feb?style=for-the-badge" alt="Browse the gallery"></a>&nbsp;
  <a href="https://github.com/limxdynamics/awesome-limx/issues/new?template=add-project.yml"><img src="https://img.shields.io/badge/Submit%20your%20project-e8710a?style=for-the-badge" alt="Submit your project"></a>
  <br>
  <sub>Entries come from public sources and do not imply endorsement by LimX Dynamics · <a href="#about-this-list">More about this list</a></sub>
</p>

<div align="center">

**Find by robot**

| [**TRON1**](robots/TRON1.md) | [**TRON2**](robots/TRON2.md) | [**Oli**](robots/Oli.md) | [**Luna**](robots/Luna.md) |
|:---:|:---:|:---:|:---:|
| 93&nbsp;projects | 46&nbsp;projects | 36&nbsp;projects | 4&nbsp;projects |

</div>

## Contents

- [Before you start](#before-you-start)
- [Locomotion & whole-body control](#locomotion--whole-body-control) — 57
  - [Terrain & perceptive locomotion](#terrain--perceptive-locomotion)
  - [RL training & sim-to-real](#rl-training--sim-to-real)
  - [Model-based control](#model-based-control)
  - [Motion tracking & retargeting](#motion-tracking--retargeting)
- [Perception & navigation](#perception--navigation) — 13
- [Manipulation](#manipulation) — 11
- [Embodied AI](#embodied-ai) — 15
- [Tools, simulation & SDK](#tools-simulation--sdk) — 36
  - [Training frameworks](#training-frameworks)
  - [Simulation & environments](#simulation--environments)
  - [Deployment & control](#deployment--control)
  - [Models & motion data](#models--motion-data)
- [Education & competitions](#education--competitions) — 17
- [Industry deployments](#industry-deployments) — 17
  - [Open source from companies](#open-source-from-companies)
  - [Awards & recognition](#awards--recognition)
- [By robot](#by-robot)
- [Contributing](#contributing)

<sub>**Code** something to run · **Tutorial** something to follow · **Paper** something to read · **News** a media report or announcement · *sim* shown only in simulation, everything else ran on a real robot · **—** not tied to one robot · **multi-robot** a general project: LimX robots are one of several it supports</sub>

## Before you start

Everything below builds on the same four steps. If you are new, walk them in
order - these are LimX's official repositories, not community projects.

> **Try it before you install anything:** the official policies and motions run in your browser on Hugging Face Spaces — [TRON1 Teleop](https://huggingface.co/spaces/limxdynamics/tron1-teleop) · [TRON2 Teleop](https://huggingface.co/spaces/limxdynamics/tron2-teleop) · [Oli Teleop](https://huggingface.co/spaces/limxdynamics/oli-teleop) · [Luna Viewer](https://huggingface.co/spaces/limxdynamics/luna-viewer).

| Step | What you need | Where to get it |
|---|---|---|
| **1 · Models** | URDF, MJCF, USD | [TRON1](https://github.com/limxdynamics/tron1-robot-description) · [TRON2](https://github.com/limxdynamics/tron2-robot-description) · [Oli](https://github.com/limxdynamics/humanoid-description) · [Luna](https://github.com/limxdynamics/luna-description) |
| **2 · Interface** | Low-level motion SDK, ROS 2 | [limxsdk-lowlevel](https://github.com/limxdynamics/limxsdk-lowlevel) (all robots) |
| **3 · Train** | RL in Isaac Lab / Isaac Gym | [TRON1](https://github.com/limxdynamics/tron1-rl-isaaclab) · [TRON2](https://github.com/limxdynamics/tron2_rl_lab) · [Oli](https://github.com/limxdynamics/humanoid-rl-isaaclab) · [Luna](https://github.com/limxdynamics/luna-beyondmimic) |
| ↳&nbsp;Sim-to-sim | MuJoCo | [TRON1](https://github.com/limxdynamics/tron1-mujoco-sim) · [TRON2](https://github.com/limxdynamics/tron2_mujoco_sim) · [Oli](https://github.com/limxdynamics/humanoid-mujoco-sim) |
| ↳&nbsp;Manipulation | Pi0.5 on TRON2 | [tron2_openpi](https://github.com/limxdynamics/tron2_openpi) · [free datasets](https://huggingface.co/collections/limxdynamics/tron-2-6aec3c3c438b8efca8e1fb83) |
| **4 · Deploy** | ONNX runtime, ROS 2, C++ | [TRON1](https://github.com/limxdynamics/tron1-rl-deploy-python) · [TRON2](https://github.com/limxdynamics/tron2_rl_deploy_python) · [Oli](https://github.com/limxdynamics/humanoid-rl-deploy-python) |
| ↳&nbsp;Policies | Pretrained ONNX, on Hugging Face | [TRON1](https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies) · [TRON2](https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies) · [Oli](https://huggingface.co/limxdynamics/oli-rl-policies) |

## Locomotion & whole-body control

_57 entries in 4 groups: 20 papers · 37 code_

### Terrain & perceptive locomotion

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-tgi-on-eden"></a>**TGI on Eden**: ports Terrain-Grounded Imagination to Eden and Genesis on an AMD GPU for stair and rough-terrain walking | `Oli`&nbsp;*sim* | [MertEcevit-ops](https://github.com/MertEcevit-ops) | 2026 | Code | [code](https://github.com/MertEcevit-ops/terrain-grounded-imagination) |
| <a id="p-ga-phl-reproduction"></a>**GA-PHL Reproduction**: rebuilds GA-PHL's terrain U-Net and walking policy, adding a two-second terrain-memory extension | `Oli`&nbsp;*sim* | [oimran99](https://github.com/oimran99) | 2026 | Code | [code](https://github.com/oimran99/reproduction-locomotion) |
| <a id="p-tron2a-perceptive-deploy"></a>**TRON2A Perceptive Deploy**: adds a wheel-foot depth-camera terrain controller to the official deployment stack, crossing stairs, gaps and bars in MuJoCo | `TRON2`&nbsp;*sim* | [Lkaho](https://github.com/Lkaho) | 2026 | Code | [code](https://github.com/Lkaho/tron2a-perceptive-deploy) |
| <a id="p-ame-2"></a>**AME-2**: attention-based map encoding for agile, generalized perceptive locomotion over sparse footholds | `TRON1`&nbsp;<sub>multi-robot</sub> | [ETH Zurich RSL](https://rsl.ethz.ch) | 2026 | Paper | [project](https://sites.google.com/leggedrobotics.com/ame-2)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2601.08485) |
| <a id="p-faststair"></a>**FastStair**: learns to run up stairs by combining a model-based foothold planner with RL | `Oli` | HIT, LimX et al. | 2026 | Paper | [project](https://npcliu.github.io/FastStair)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2601.10365)&nbsp;·&nbsp;[video](https://youtu.be/SoLBK7VEGDo) |
| <a id="p-steppingstonelocomotion"></a>**SteppingStoneLocomotion**: three-stage PPO curriculum for crossing stepping stones: blind, then depth vision, then a state estimator | `TRON1`&nbsp;*sim* | [Yiyou6](https://github.com/Yiyou6) | 2026 | Code | [code](https://github.com/Yiyou6/SteppingStoneLocomotion)&nbsp;·&nbsp;[video](https://www.youtube.com/watch?v=vs608-L7kl0) |
| <a id="p-height-adjustable-wheel-legged-rl"></a>**Height-Adjustable Wheel-Legged RL**: terrain adaptation with body-height adjustment on wheel-foot TRON1 | `TRON1` | GUET, SJTU, ZJU | 2026 | Paper | [paper](https://doi.org/10.1109/amc67705.2026.11435832) |
| <a id="p-reference-guided-stair-climbing"></a>**Reference-Guided Stair Climbing**: reference-guided RL for wheel-foot TRON1 on stairs, bachelor's thesis | `TRON1`&nbsp;*sim* | Uppsala University | 2026 | Paper | [paper](http://urn.kb.se/resolve?urn=urn:nbn:se:uu:diva-594330) |
| <a id="p-ame-locomotion-tron2a"></a>**AME Locomotion for TRON2A**: AME reproduction in Isaac Lab, extended with a TRON2A legged environment | `TRON2`&nbsp;*sim* | [possibleustc](https://github.com/possibleustc) | 2026 | Code | [code](https://github.com/possibleustc/AME_Locomotion) |
| <a id="p-offline-visual-encoder-biped"></a>**Offline Visual Encoder for Biped Locomotion**: vision-based locomotion with a depth-to-height encoder trained offline, then frozen for policy learning | `TRON1` | Huazhong University of Science and Technology | 2026 | Paper | [paper](https://doi.org/10.1109/access.2026.3686506) |
| <a id="p-barlowwalk"></a>**BarlowWalk**: self-supervised Barlow Twins representations of terrain for adaptive locomotion | `TRON1`&nbsp;*sim* | HIT Shenzhen | 2025 | Paper | [paper](https://arxiv.org/abs/2508.00939) |
| <a id="p-ctbc"></a>**CTBC**: contact-triggered blind stair climbing for wheeled bipeds, learned from instruction trajectories | `TRON1` | Shanghai University, COWAROBOT | 2025 | Paper | [project](https://ctbc-for-wheeled-bipedal-robots.github.io/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2509.02986) |
| <a id="p-ga-phl"></a>**GA-PHL**: perceptive walking that adapts gait timing using terrain rebuilt under the robot in real time | `Oli` | USTC, LimX et al. | 2025 | Paper | [project](https://ga-phl.github.io/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2512.07464) |
| <a id="p-lipm-guided-rl"></a>**LIPM-Guided RL**: LIPM-inspired rewards for stable, disturbance-resistant perceptive walking outdoors | `TRON1` | SUSTech CLEAR Lab, HKUST et al. | 2025 | Paper | [paper](https://arxiv.org/abs/2509.09106) |

### RL training & sim-to-real

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-tron1-rl-getup"></a>**TRON1 RL Get-Up**: trains a wheel-foot fall-recovery policy with teacher-student reinforcement learning, exports ONNX and verifies it in MuJoCo | `TRON1`&nbsp;*sim* | [shanzhetong](https://github.com/shanzhetong) | 2026 | Code | [code](https://github.com/shanzhetong/tron1-rl-getup) |
| <a id="p-c3-lorm"></a>**C3-LoRM**: one policy for rolling, walking, jumping and rough terrain on a wheel-legged robot, via command-conditioned low-rank modulation, deployed zero-shot on hardware | `TRON1` | HIT Shenzhen, Zhongguancun Academy | 2026 | Paper | [paper](https://arxiv.org/abs/2612.11178) |
| <a id="p-hu-d03-rl-kaggle"></a>**HU_D03 RL on a Free GPU**: locomotion and motion-tracking policies for the earlier-generation Oli model in mjlab, trained on a free Kaggle GPU | `Oli`&nbsp;*sim* | [nht-cyb](https://github.com/nht-cyb) | 2026 | Code | [code](https://github.com/nht-cyb/hu_d03_rl) |
| <a id="p-biped-rl-with-pathfinding"></a>**Biped RL with Pathfinding**: Isaac Lab training environment with custom goals and pathfinding toward them | `TRON1`&nbsp;*sim* | [shandilya1998](https://github.com/shandilya1998) | 2026 | Code | [code](https://github.com/singhaman1750/biped-rl-isaaclab-iisc) |
| <a id="p-osram"></a>**OSRAM**: corrects residual tracking error on hardware online by modeling the closed-loop system | `TRON1` | [Duke University](https://github.com/generalroboticslab) | 2026 | Code | [code](https://github.com/generalroboticslab/OSRAM) |
| <a id="p-rl-tron1"></a>**TRON1 Teacher-Student RL**: Isaac Lab locomotion training for the point-foot version, with a teacher-student setup | `TRON1`&nbsp;*sim* | [Jiakang Ma](https://github.com/Jiakang-Ma) | 2026 | Code | [code](https://github.com/Jiakang-Ma/rl-tron1) |
| <a id="p-tron1-sliding-analysis"></a>**TRON1 Sliding Analysis**: finds at which ground friction a wheel-foot policy starts to drift, checked in Isaac and MuJoCo | `TRON1`&nbsp;*sim* | [Shukashuki](https://github.com/Shukashuki) | 2026 | Code | [code](https://github.com/Shukashuki/tron1-sliding-analysis) |
| <a id="p-vaps"></a>**VAPS**: picks between continuing, aborting or a safe fall during flips, shown with real side flips | `Oli`&nbsp;<sub>multi-robot</sub> | TU Darmstadt, RIG, LimX et al. | 2026 | Paper | [project](https://vaps-r-al.github.io/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2610.01397) |
| <a id="p-wf_tron1a-stand-still-policy"></a>**Wheel-Foot TRON1 Stand-Still Policy**: retuned RL rewards so the wheel-foot robot holds still at zero velocity instead of drifting | `TRON1`&nbsp;*sim* | [F-Morry](https://github.com/F-Morry) | 2026 | Code | [code](https://github.com/F-Morry/limx_rl) |
| <a id="p-where-to-learn"></a>**Where-to-Learn**: uses analytical policy gradients to steer where on-policy RL explores | `TRON1` | ZJU, SUSTech | 2026 | Paper | [project](https://wheretolearn.github.io)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2603.27317)&nbsp;·&nbsp;[video](https://www.youtube.com/watch?v=DztdUyh_LVk) |
| <a id="p-zetin-tron1-deploy"></a>**Zetin TRON1 Deploy**: deploys the team's policies in MuJoCo and on point-foot and sole-foot hardware | `TRON1` | [Chanjun Lee (UOS Zetin)](https://github.com/chanjun-nyam) | 2026 | Code | [code](https://github.com/chanjun-nyam/Zetin-Humanoid-RL-Deploy) |
| <a id="p-sf_tron-ext-estimator"></a>**Sole-Foot TRON1 Disturbance Estimator**: history-based disturbance estimator added to a depth-perceptive residual policy | `TRON1`&nbsp;*sim* | [EVENWaterOne](https://github.com/EVENWaterOne) | 2026 | Code | [code](https://github.com/EVENWaterOne/SF_TRON_Ext-estimator) |
| <a id="p-imfs"></a>**IMFS**: foothold planning with a world model and foothold tracking on sole-foot TRON1 in Isaac Gym | `TRON1`&nbsp;*sim* | [Fleming-Sung](https://github.com/Fleming-Sung) | 2026 | Code | [code](https://github.com/Fleming-Sung/imfs) |
| <a id="p-shape-your-body"></a>**Shape Your Body**: value-gradient design search across 50 legged robots, TRON1 with its own training config | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [nico-bohlinger](https://github.com/nico-bohlinger) | 2026 | Code | [code](https://github.com/nico-bohlinger/shape-your-body) |
| <a id="p-model-based-gait-planning-rl"></a>**Model-Based Gait Planning RL**: 3D-LIPM reference gaits replace hand-tuned gait rewards in RL training | `TRON1` | Harbin Institute of Technology | 2026 | Paper | [paper](https://doi.org/10.1016/j.birob.2026.100338) |
| <a id="p-him-pim-isaac-lab"></a>**HIM-PIM Isaac Lab**: compares HIM and PIM locomotion in Isaac Lab on stairs, slopes and under pushes | `TRON1`&nbsp;*sim* | [DongyangLin](https://github.com/DongyangLin) | 2025 | Code | [code](https://github.com/DongyangLin/HIM-PIM-isaaclab) |
| <a id="p-leggedrobotslab"></a>**LeggedRobotsLab**: Isaac Lab locomotion training with MuJoCo sim-to-sim and real deployment, for Go1 and TRON1 | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [Guohua Zhang](https://github.com/guohua-zhang) | 2025 | Code | [code](https://github.com/guohua-zhang/LeggedRobotsLab) |
| <a id="p-multi-loco"></a>**Multi-Loco**: a single diffusion-model policy that controls both point-foot and wheel-foot robots | `TRON1`&nbsp;<sub>multi-robot</sub> | SUSTech CLEAR Lab, Notre Dame, ZJUI, LimX | 2025 | Code | [project](https://multi-loco.github.io)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2506.11470)&nbsp;·&nbsp;[code](https://github.com/clearlab-sustech/multi_loco_isaacgym) |
| <a id="p-pvp"></a>**PvP**: contrastive learning between proprioceptive and privileged states for data-efficient whole-body control | `Oli` | PolyU, USTC et al. | 2025 | Paper | [paper](https://arxiv.org/abs/2512.13093) |
| <a id="p-tron-camp-wheel-foot-deployment"></a>**TRON Camp Wheel-Foot Deployment**: wheel-foot policy adapted and run on the physical robot for TRON Camp 2025 | `TRON1` | [Yitao Zeng](https://github.com/24zen0) | 2025 | Code | [code](https://github.com/24zen0/Deployment_of_wheelfoot_tron) |
| <a id="p-ptrl"></a>**PTRL**: prior transfer between robots to cut RL training time, tested on Go2 and TRON1 | `TRON1`&nbsp;<sub>multi-robot</sub> | HIT Shenzhen, Soochow University | 2025 | Paper | [paper](https://arxiv.org/abs/2504.05629) |
| <a id="p-anybipe"></a>**AnyBipe**: end-to-end framework where language models guide reward design, training and deployment of biped policies | `TRON1` | [SJTU](https://github.com/sjtu-mvasl-robotics) | 2024 | Code | [code](https://github.com/sjtu-mvasl-robotics/AnyBipe) |

### Model-based control

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-learning-enhanced-pmp-mpc"></a>**Learning-Enhanced PMP-MPC**: centroidal MPC solved with a Pontryagin optimizer plus a learned residual, tested in MuJoCo | `TRON1`&nbsp;*sim* | [Markwcl2004](https://github.com/Markwcl2004) | 2026 | Code | [paper](https://doi.org/10.1109/ASCC70886.2026.11701800)&nbsp;·&nbsp;[code](https://github.com/Markwcl2004/PMP_based_Bipedal_MPC) |
| <a id="p-whole-body-humanoid-mpc"></a>**Whole-Body Humanoid MPC**: nonlinear whole-body MPC for humanoid loco-manipulation, with a 31-DoF Oli example in MuJoCo | `Oli`&nbsp;*sim* | [Tianxing Liu](https://github.com/liuskywalkerjskd) | 2026 | Code | [code](https://github.com/liuskywalkerjskd/humanoid_mpc) |
| <a id="p-power-bounded-inverted-pendulum"></a>**Power-Bounded Inverted Pendulum**: power-bounded maximum-speed model for bipeds, used to retune the robot's joint motor parameters | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | Zhejiang University | 2026 | Paper | [paper](https://doi.org/10.1007/s10409-026-25928-x) |
| <a id="p-hierarchical-nmpc-stsmc"></a>**Hierarchical NMPC + STSMC**: hierarchical nonlinear MPC with super-twisting sliding mode control for wheel-foot TRON1 under uncertainties | `TRON1`&nbsp;*sim* | [pjmcconnellogue](https://github.com/pjmcconnellogue) | 2026 | Code | [paper](https://doi.org/10.1002/rnc.70845)&nbsp;·&nbsp;[code](https://github.com/pjmcconnellogue/Hierarchical-Nonlinear-MPC-and-Super-Twisting-Sliding-Mode-Control-for-a-Wheeled-Biped-Robot-) |
| <a id="p-two-wheeled-robot-lqr"></a>**Two-Wheeled Robot LQR**: LQR and whole-body control for wheel-foot TRON1, thesis project | `TRON1`&nbsp;*sim* | [alpttex19](https://github.com/alpttex19) | 2025 | Code | [code](https://github.com/alpttex19/Two_Wheeled_Robot_LQR) |
| <a id="p-bipedal-mpc"></a>**Bipedal MPC**: convex MPC with whole-body control for walking in MuJoCo, built on ROS 2 | `TRON1`&nbsp;*sim* | [SUSTech CLEAR Lab](https://github.com/clearlab-sustech) | 2024 | Code | [code](https://github.com/clearlab-sustech/Bipedal_MPC) |

### Motion tracking & retargeting

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-emr"></a>**EMR**: retargets human motion to 14 humanoids and 8 dexterous hands on CPU, with streaming teleoperation | `Oli`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | Southeast University, MBZUAI | 2026 | Code | [project](https://rcl-robotics.github.io/emr-project/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2612.03948)&nbsp;·&nbsp;[code](https://github.com/Beat-in-our-hearts/EMR) |
| <a id="p-canonmimic"></a>**CanonMimic**: cross-embodiment motion tracker trained on 15 humanoids and evaluated zero-shot on eight unseen robots | `Oli` `Luna`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [seerier](https://github.com/seerier) | 2026 | Code | [project](https://canonmimic.github.io)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2612.17317)&nbsp;·&nbsp;[code](https://github.com/seerier/CanonMimic) |
| <a id="p-ura"></a>**URA**: improves humanoid motion trackers with minutes of real-world rollouts across five robot platforms | `Oli` | Galbot, Shandong University, HKU et al. | 2026 | Paper | [project](https://ura-humanoid.github.io/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2612.29055) |
| <a id="p-xretarget"></a>**XRetarget**: retargets motion between six humanoids by transferring link orientations and foot-contact timing under geometric constraints | `Oli`&nbsp;*sim* | NUDT, HKU et al. | 2026 | Paper | [project](https://sakuborder.github.io/XRetarget/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2612.23821) |
| <a id="p-oli-ramwong"></a>**Oli Ramwong**: retargets Thai ramwong dance from video to the 31-joint humanoid with GVHMR and GMR, with Kaggle notebooks | `Oli`&nbsp;*sim* | [supat-roong](https://github.com/supat-roong) | 2026 | Code | [code](https://github.com/supat-roong/oli-ramwong-public) |
| <a id="p-tron1-learning-from-human"></a>**TRON1 Learning from Human**: wheel-foot jump learned from CMU motion capture in Isaac Sim, then run unchanged in MuJoCo | `TRON1`&nbsp;*sim* | [Shukashuki](https://github.com/Shukashuki) | 2026 | Code | [code](https://github.com/Shukashuki/tron1-learning-from-human) |
| <a id="p-any2any"></a>**Any2Any**: transfers a pretrained whole-body tracking model to new humanoids with little adaptation | `Oli` `Luna` | LimX | 2026 | Code | [paper](https://arxiv.org/abs/2605.23733)&nbsp;·&nbsp;[code](https://github.com/Ming827/any2any_sonic2Oli) |
| <a id="p-chip-for-oli"></a>**CHIP for Oli**: CHIP adaptive-compliance motion tracking task, ported and trained on mjlab | `Oli`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | Code | [code](https://github.com/Matt14-mander/chip-oli) |
| <a id="p-supermimic-for-oli"></a>**SuperMimic for Oli**: SuperMimic world-model whole-body control, with one policy tracking 40 motions | `Oli`&nbsp;*sim* | [Tianxing Liu](https://github.com/liuskywalkerjskd) | 2026 | Code | [code](https://github.com/liuskywalkerjskd/supermimic_oli) |
| <a id="p-tron1-wf-mimic"></a>**Wheel-Foot TRON1 Dance Mimic**: imitates human dance on the wheel-foot biped and studies which motions the morphology can do | `TRON1`&nbsp;*sim* | [HUST-dolores](https://github.com/HUST-dolores) | 2026 | Code | [code](https://github.com/HUST-dolores/tron1-wf-mimic) |
| <a id="p-robot-lab-srl-oli-mimic"></a>**Oli Mimic Tasks for robot_lab**: robot_lab extension that adds motion-mimic training tasks in Isaac Lab | `Oli`&nbsp;*sim* | [song-hl](https://github.com/song-hl) | 2026 | Code | [code](https://github.com/song-hl/robot_lab_srl) |
| <a id="p-robot-retargeter"></a>**Robot Retargeter**: retargets SMPL-X or other robots' motion to humanoids, with a dedicated config for this robot | `Oli`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [ccrpRepo](https://github.com/ccrpRepo) | 2026 | Code | [code](https://github.com/ccrpRepo/robot_retargeter) |
| <a id="p-timo"></a>**Timo**: kinematics-aware multimodal diffusion transformer for text-to-motion; generated motions are retargeted and run on Oli and Luna | `Oli` `Luna` | LimX | 2026 | Paper | [project](https://kyfafyd.wang/projects/timo)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2609.30761) |
| <a id="p-hu-d03-rl-mjlab"></a>**Earlier-Generation Oli RL in mjlab**: locomotion and motion-imitation policies for the HU_D03 model, trained in mjlab (Vietnamese) | `Oli`&nbsp;*sim* | [KhanhPham248](https://github.com/KhanhPham248) | 2026 | Code | [code](https://github.com/KhanhPham248/LimX_HU_D03_rl_mjlab) |
| <a id="p-multi-embodiment-retargeting"></a>**Multi-Embodiment Retargeting**: graph-conditioned diffusion model that retargets one motion across robots of different structure | `TRON1` `Oli`&nbsp;*sim* | SUSTech, HKUST et al. | 2025 | Paper | [paper](https://arxiv.org/abs/2505.20857) |

## Perception & navigation

_13 entries: 3 papers · 10 code_

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-robot-friendly-building-retrofit"></a>**Robot-Friendly Building Retrofit**: retrofits a five-story office so TRON1, T300 and Go2 can map and operate sequentially | `TRON1` | M3 Systems, Kyung Hee University | 2026 | Paper | [paper](https://doi.org/10.7315/cde.2026.476) |
| <a id="p-tron1-ros-noetic-nav-locomotion-sim"></a>**TRON1 Noetic Navigation & Locomotion Sim**: 3D LiDAR SLAM, dynamic pedestrian avoidance and wheel-foot RL locomotion in one ROS Noetic project | `TRON1`&nbsp;*sim* | [lilivid](https://github.com/lilivid), Chongqing University | 2026 | Code | [code](https://github.com/lilivid/tron1-ros-noetic-nav-locomotion-sim) |
| <a id="p-tron1_navrl"></a>**TRON1 NavRL**: trains only a high-level navigation policy with RL in Isaac Lab, reusing existing gait policies (Korean) | `TRON1`&nbsp;*sim* | [jongbob1918](https://github.com/jongbob1918) | 2026 | Code | [code](https://github.com/jongbob1918/tron1_navrl) |
| <a id="p-tron1-multi-floor-navigation"></a>**TRON1 Multi-floor Navigation**: flat driving, floor changes and stairs as one mission (Korean) | `TRON1` | [justpastmarch](https://github.com/justpastmarch) | 2026 | Code | [code](https://github.com/justpastmarch/TRON1_multifloor-navigation) |
| <a id="p-geometric-candidate-modes"></a>**Geometric Candidate Modes**: learning navigation from multimodal demonstrations, sim-trained policy transferred to TRON1 | `TRON1` | Ohio State University | 2026 | Paper | [paper](https://arxiv.org/abs/2610.20241) |
| <a id="p-ros2_gnss_waypoint_nav"></a>**GNSS Waypoint Navigation**: map-free outdoor waypoint navigation with RTK GNSS, MID360 and Nav2, with a TRON1 base bridge | `TRON1` | [WHU BRAIN Lab](https://github.com/Whu-BrainLab) | 2026 | Code | [code](https://github.com/Whu-BrainLab/ros2_gnss_waypoint_nav) |
| <a id="p-lightnav-0"></a>**LightNav-0**: VLM navigation stack with MPC tracking and a web panel, adapters for Go2 and TRON1 | `TRON1`&nbsp;<sub>multi-robot</sub> | [Light Origins](https://github.com/lightorigins) | 2026 | Code | [paper](https://arxiv.org/abs/2608.30935)&nbsp;·&nbsp;[code](https://github.com/lightorigins/LightNav-0)&nbsp;·&nbsp;[model](https://huggingface.co/LightOriginsHQ/LightNav-0) |
| <a id="p-gps-tron1"></a>**GPS-TRON1**: outdoor waypoint navigation with GNSS and FAST-LIO localization, plus local collision safety | `TRON1` | [potatoHu-a](https://github.com/potatoHu-a) | 2026 | Code | [code](https://github.com/potatoHu-a/GPS-TRON1) |
| <a id="p-wf_tron1a-lidar-navigation"></a>**Wheel-Foot TRON1 LiDAR Odometry**: adds 2D LiDAR odometry (RF2O) to correct wheel odometry when a wheel slips or sticks | `TRON1` | [F-Morry](https://github.com/F-Morry) | 2026 | Code | [code](https://github.com/F-Morry/limx_ws) |
| <a id="p-tron-1-struzzo"></a>**TRON-1 Struzzo**: Gazebo and ROS 2 setup for autonomous navigation with an onboard Jetson | `TRON1` | [enfff](https://github.com/enfff) | 2025 | Code | [code](https://github.com/enfff/tron1-gazebo-ros2) |
| <a id="p-neupan-on-tron1"></a>**NeuPAN on TRON1**: ROS navigation with A* global planning and NeuPAN end-to-end local obstacle avoidance | `TRON1` | [WikHClean](https://github.com/WikHClean) | 2025 | Code | [code](https://github.com/WikHClean/-ROS1-NeuPAN-TRON1-) |
| <a id="p-3d-navigation-with-pct-planner"></a>**3D Navigation with PCT Planner**: PCT planner 3D navigation through rooms and up stairs with a Mid360 LiDAR, on the real robot | `TRON1` | [81578823](https://github.com/81578823) | 2025 | Code | [code](https://github.com/81578823/3D_navigation_PCTplanner) |
| <a id="p-terrain-aware-lio-legged-wheel"></a>**Terrain-Aware LiDAR-Inertial Odometry**: LiDAR-inertial odometry with terrain modeling for legged-wheel robots, tested outdoors on wheel-foot TRON1 | `TRON1` | Shanghai Jiao Tong University | 2025 | Paper | [paper](https://arxiv.org/abs/2509.26222) |

## Manipulation

_11 entries: 5 papers · 6 code_

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-rapid"></a>**RAPID**: distils black-box VLA, world-action and agentic teacher policies into compact whole-body controllers, refined with human corrections | `Oli` | HKU, LimX, TU Delft | 2026 | Paper | [project](https://song-kun.github.io/RAPID/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2611.41658) |
| <a id="p-cola-on-tron2"></a>**COLA on TRON2**: COLA human-robot collaborative carrying, ported from Unitree G1 | `TRON2`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | Code | [code](https://github.com/Matt14-mander/COLA_TRON2) |
| <a id="p-holistic-loco-manipulation"></a>**Holistic Loco-Manipulation**: RL whole-body controller mapping 6-DoF end-effector targets to leg and arm actions on TRON1 with an arm | `TRON1` | ZJU-UIUC, LimX | 2026 | Paper | [paper](https://arxiv.org/abs/2609.18930) |
| <a id="p-tron1-to-ur5e-bottle-transfer"></a>**TRON1-to-UR5e Bottle Transfer**: biped carries a bottle to a handover zone where a UR5e arm grasps it, in MuJoCo (Korean) | `TRON1`&nbsp;*sim* | [Centaucyan](https://github.com/Centaucyan) | 2026 | Code | [code](https://github.com/Centaucyan/Proj_Transferring_bottle_from_tron1_to_ur5e_in_mujoco_env) |
| <a id="p-cooperative-transportation"></a>**Cooperative Transportation**: two robots carry one load together, in wheel-foot TRON1 pairs or TRON2 pairs | `TRON1` `TRON2`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | Code | [code (TRON1)](https://github.com/Matt14-mander/Multiple_Humanoid_Cooperative_Transportation)&nbsp;·&nbsp;[code (TRON2)](https://github.com/Matt14-mander/tron2-cooperative-carrying) |
| <a id="p-cwi"></a>**CWI**: composite whole-body imitation combining mocap and commands for walking while manipulating | `Oli` | LimX, HKU et al. | 2026 | Paper | [project](https://cwi-ral.github.io/CWI-RAL-Webpage/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2606.27676) |
| <a id="p-arm-tron"></a>**Arm-TRON**: one-armed biped with three swappable foot types, with RL whole-body control for each | `TRON1` | SUSTech, ZJU et al. | 2026 | Paper | [paper](https://doi.org/10.1109/TMECH.2026.3727546) |
| <a id="p-mobile-pedipulation"></a>**Mobile Pedipulation**: hierarchical NMPC that lets wheel-foot TRON1 slide objects with its wheeled legs, RA-L | `TRON1` | University of Michigan | 2026 | Paper | [paper](https://arxiv.org/abs/2606.19233) |
| <a id="p-tron2-vision-teleoperation"></a>**TRON2 Vision Teleoperation**: camera-based arm and hand tracking teleoperates the dual-arm robot with an ORCA hand (Spanish) | `TRON2`&nbsp;*sim* | [Aremanky](https://github.com/Aremanky) | 2026 | Code | [code](https://github.com/Aremanky/Teleoperacion-tron-2) |
| <a id="p-umi-on-tron1"></a>**UMI on Tron1**: UMI manipulation skills with an ARX5 arm, run on the real robot | `TRON1` | [Czy213hd](https://github.com/Czy213hd) | 2025 | Code | [code](https://github.com/Czy213hd/umi-on-tron-lab) |
| <a id="p-quest-vr-teleop-for-oli"></a>**Quest VR Teleop for Oli**: Meta Quest teleoperation of both arms, grippers and head, with live camera video in the headset | `Oli` | [MSTLE](https://github.com/MSTLE) | 2025 | Code | [code](https://github.com/MSTLE/Limx_teleoperate-end_pose) |

## Embodied AI

_15 entries: 2 papers · 13 code_

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-tron2-blue-box-qr-scan-policy"></a>**TRON2 Blue-Box QR Scan Policy**: OpenPI Pi0.5 checkpoint for sorting items, scanning QR codes and placing them on a conveyor | `TRON2` | [voniu](https://huggingface.co/voniu) | 2026 | Code | [model](https://huggingface.co/voniu/tron2-blue-box-qr-scan-pi05) |
| <a id="p-fast-rua-tron2"></a>**Fast-RUA for TRON2**: adapts Fast-RUA to the dual-arm robot with RGB-D perception, SAM3 segmentation, a motion bridge and episode replay | `TRON2` | [bcTiann](https://github.com/bcTiann) | 2026 | Code | [code](https://github.com/bcTiann/Fast-RUA-TRON2) |
| <a id="p-fast-rua-duplex-on-tron2"></a>**Fast-RUA Duplex on TRON2**: overlaps model output with robot motion in a dual-arm simulation grasp task | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | Code | [code](https://github.com/zengxiong111/Fast-RUA-Duplex-TRON2) |
| <a id="p-parallax"></a>**Parallax**: training-free visual-choice manipulation harness for frozen VLMs, evaluated on the dual-arm robot in MuJoCo | `TRON2`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [trantor2nd](https://github.com/trantor2nd) | 2026 | Code | [code](https://github.com/trantor2nd/Parallax) |
| <a id="p-oli-via"></a>**Oli Voice Interaction App**: offline voice chat on the onboard Jetson Orin NX, with Whisper, a local LLM and Piper TTS through the SDK audio API | `Oli` | [VonBoltStudios](https://github.com/VonBoltStudios) | 2026 | Code | [code](https://github.com/VonBoltStudios/oli-via) |
| <a id="p-tron1-hermes-agent"></a>**Tron 1 Hermes Agent**: self-improving local AI agent that drives the robot in MuJoCo on a Mac | `TRON1`&nbsp;*sim* | [justinsuo](https://github.com/justinsuo) | 2026 | Code | [code](https://github.com/justinsuo/tron1-hermes-agent) |
| <a id="p-agentic-locomanip"></a>**Agentic Loco-Manipulation**: a local vision-language model plans navigation and pick-and-place by calling robot tools, with the official WF_TRON2A policy on the legs; runs in a free Kaggle notebook | `TRON2`&nbsp;*sim* | [supat-roong](https://github.com/supat-roong) | 2026 | Code | [code](https://github.com/supat-roong/agentic-locomanip)&nbsp;·&nbsp;[notebook](https://www.kaggle.com/code/supatroongpraiwan/agentic-loco-manipulation-with-a-local-vlm) |
| <a id="p-cap-x-tron2"></a>**CaP-X-Tron2**: code-as-policy for the DACH_TRON2A gripper, where an LLM writes Python for cube lift and pick-and-place, with a web evaluation UI | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | Code | [code](https://github.com/zengxiong111/CaP-X-Tron2) |
| <a id="p-oli-voice-interaction"></a>**Oli Voice Interaction**: ROS 2 voice system with offline and online speech recognition, LLM dialogue and action commands | `Oli` | [zhilin2025](https://github.com/zhilin2025) | 2026 | Code | [code](https://github.com/zhilin2025/oli_audio) |
| <a id="p-hwam"></a>**HWAM**: humanoid world action model that generates future states and actions jointly | `Oli` | LimX | 2026 | Paper | [project](https://hwam.vercel.app/)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2610.12026) |
| <a id="p-acg-wam"></a>**ACG-WAM**: world-action model predicting action-conditioned geometric latents, tested with dexterous hands | `TRON2` | BIT, LimX | 2026 | Code | [project](https://RoboOpus.github.io/ACG-WAM)&nbsp;·&nbsp;[paper](https://arxiv.org/abs/2610.06965)&nbsp;·&nbsp;[code](https://github.com/RoboOpus/ACG-WAM) |
| <a id="p-drifting-action-heads-for-gr00t-n17"></a>**GR00T Drifting Heads**: replaces GR00T N1.7's diffusion action head with a one-step drifting head to cut inference cost | `TRON2` | ZJU-UIUC, LimX | 2026 | Paper | [paper](https://arxiv.org/abs/2609.18108) |
| <a id="p-tron2-garment-feeder"></a>**TRON2 Garment Feeder**: Pi0.5 policy fine-tuned for a two-arm garment-feeding task | `TRON2` | [voniu](https://huggingface.co/voniu) | 2026 | Code | [model](https://huggingface.co/voniu/tron2-garment-feeder-button-pi05) |
| <a id="p-tron2-lerobot-datasets"></a>**TRON2 LeRobot Datasets**: pick-and-place, folding and pouring datasets in LeRobot format, with GR00T fine-tuned on them | `TRON2` | [trantor2nd](https://huggingface.co/trantor2nd) | 2026 | Code | [model](https://huggingface.co/models?author=trantor2nd&search=tron2)&nbsp;·&nbsp;[dataset](https://huggingface.co/datasets?author=trantor2nd&search=tron2) |
| <a id="p-troncamp-pi05-policies"></a>**TRONCamp Pi0.5 Policies**: Pi0.5 checkpoints for flower arranging and cloth folding, from TRONCamp | `TRON2` | [toki1231](https://huggingface.co/toki1231) | 2026 | Code | [model](https://huggingface.co/toki1231) |

## Tools, simulation & SDK

_36 tools in 4 groups_

### Training frameworks

| Project | Robot | Author / Org | Year | Links |
|---|---|---|---|---|
| <a id="p-rl-robot-lab"></a>**RL Robot Lab**: multi-robot RL lab with an 8-DoF biped walking curriculum, reward tooling and experiment tracking | `TRON1`&nbsp;<sub>multi-robot</sub> | [frenb](https://github.com/frenb) | 2026 | [code](https://github.com/frenb/rl-robotlab) |
| <a id="p-rapidwm-wheel-legged-rl"></a>**RapidWM Wheel-Legged RL**: world-model RL framework with a config per robot, validated on nine wheel-legged platforms (Chinese) | `TRON1` `TRON2`&nbsp;<sub>multi-robot</sub> | [RadiantForever](https://github.com/RadiantForever) | 2026 | [project](https://radiantforever.github.io/RapidWM_WheelLeg_RL/)&nbsp;·&nbsp;[code](https://github.com/RadiantForever/RapidWM_WheelLeg_RL) |
| <a id="p-eden"></a>**Eden**: agent-native robot learning framework with Oli training tasks, a locomotion policy, retargeting and real-robot deployment through the LimX SDK | `Oli`&nbsp;<sub>multi-robot</sub> | [embodied-ai-nexus](https://github.com/embodied-ai-nexus) | 2026 | [code](https://github.com/embodied-ai-nexus/Eden)&nbsp;·&nbsp;[dataset](https://huggingface.co/datasets/Kashu7100/eden_assets/tree/main/humanoids/limx_oli) |
| <a id="p-tron1-rl-mjlab"></a>**TRON1 RL on mjlab**: wheel-foot locomotion training and ONNX export on mjlab | `TRON1` | [Xinchen Yao](https://github.com/hoscy) | 2025 | [code](https://github.com/hoscy/tron1-rl-mjlab) |
| <a id="p-leggedgym-ex"></a>**LeggedGym-Ex**: legged_gym on Genesis, Isaac Gym and Isaac Sim | `TRON1`&nbsp;<sub>multi-robot</sub> | [Yasen Jia](https://github.com/lupinjia) | 2024 | [code](https://github.com/lupinjia/LeggedGym-Ex) |
| <a id="p-bipedal_locomotion_isaaclab"></a>**Bipedal Locomotion on Isaac Lab**: Isaac Lab training on flat, rough and stair terrain, with sim-to-real | `TRON1` | [Andy-xiong6 (SUSTech)](https://github.com/Andy-xiong6) | 2024 | [code](https://github.com/Andy-xiong6/bipedal_locomotion_isaaclab) |

### Simulation & environments

| Project | Robot | Author / Org | Year | Links |
|---|---|---|---|---|
| <a id="p-tron2-dual-arm-sim-lab"></a>**TRON2 Dual-Arm Sim Lab**: runs DACH dual-arm and head trajectory tracking in MuJoCo, and verifies SDK joint-state ordering and timing (Chinese) | `TRON2`&nbsp;*sim* | [wtgst1122](https://github.com/wtgst1122) | 2026 | [code](https://github.com/wtgst1122/tron2-sim-lab) |
| <a id="p-roqsim"></a>**roqsim**: plugin-driven MuJoCo simulator with a dedicated Oli locomotion plugin, policy and scene alongside other robots | `Oli`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [cps-test-lab](https://github.com/cps-test-lab) | 2026 | [code](https://github.com/cps-test-lab/roqsim) |
| <a id="p-tron2-mani-sim"></a>**TRON2-Mani-Sim**: simulation bridge for the official dual-arm controller, exposing MoveJ, MoveL and Servo commands over MuJoCo or Isaac Sim | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/tron2-mani-sim) |
| <a id="p-revobench-tron2"></a>**RevoBench-TRON2**: RevoBench adapter with dual Revo3 hands and tactile sensing, covering 32 scenes in Isaac Sim | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/revobench-tron2) |
| <a id="p-tron2-manipulation-isaac"></a>**TRON2 Manipulation in Isaac Sim**: runs the official TRON2A dual-arm manipulation controller against an Isaac Sim motor simulator, checked against the MuJoCo version | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/tron2_manipulation_isaac) |
| <a id="p-tron2-wuji-bag-replay"></a>**TRON2 Wuji Hand Replay**: replays recorded robot and Wuji hand trajectories in Isaac Sim | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/tron2-wuji-bag-replay) |
| <a id="p-metalsim"></a>**MetalSim**: Apple-silicon simulation and learning stack with a dedicated TRON1 module: simulator, controllers and robot bridge | `TRON1`&nbsp;<sub>multi-robot</sub> | [Aditya Pulipaka](https://github.com/pulipakaa24) | 2026 | [code](https://github.com/pulipakaa24/MetalSim) |
| <a id="p-robot-sim-docker"></a>**Robot Sim Docker**: containers for ROS 2 with LimX Gazebo, Isaac Lab, LeIsaac and MuJoCo on one host | `TRON1` | [Aklva](https://github.com/Aklva) | 2026 | [code](https://github.com/Aklva/robot-sim-docker) |
| <a id="p-limx-robotics-mcp"></a>**LimX Robotics MCP Server**: MCP server that lets AI agents load MuJoCo models, control joints and run policies | `TRON1` `Oli` | [sandraschi](https://github.com/sandraschi) | 2026 | [code](https://github.com/sandraschi/limx-robotics-mcp) |
| <a id="p-tron_docker_sim"></a>**TRON Docker Sim**: runs the ROS 2 Gazebo simulation in a container with GUI forwarding | `TRON1` | [The-RoboTUM](https://github.com/The-RoboTUM) | 2026 | [code](https://github.com/The-RoboTUM/tron_docker_sim) |
| <a id="p-gewu-unity-rl-playground"></a>**Gewu (Unity RL Playground)**: Unity RL training platform that ships TRON1 walking, driving and jumping policies | `TRON1`&nbsp;<sub>multi-robot</sub> | [loongOpen](https://github.com/loongOpen) | 2025 | [paper](https://arxiv.org/abs/2503.05146)&nbsp;·&nbsp;[code](https://github.com/loongOpen/Unity-RL-Playground) |
| <a id="p-arc-bridge"></a>**ARC Bridge**: LCM bridge that connects a nominal robot controller to the MuJoCo simulator | `TRON1` | [UMich ARCaD Lab](https://github.com/ARCaD-Lab-UM) | 2024 | [code](https://github.com/ARCaD-Lab-UM/arc-bridge) |

### Deployment & control

| Project | Robot | Author / Org | Year | Links |
|---|---|---|---|---|
| <a id="p-tenstorrent-p150-ports"></a>**Tenstorrent P150 Ports**: ports the official PF_TRON1A and SF_TRON2A locomotion policies to offline inference on Blackhole P150B | `TRON1` `TRON2` | [Haverbex](https://huggingface.co/Haverbex) | 2026 | [model (TRON1)](https://huggingface.co/Haverbex/TRON1-PointFoot-P150)&nbsp;·&nbsp;[model (TRON2)](https://huggingface.co/Haverbex/TRON2-SoleFoot-P150) |
| <a id="p-stator-teleop"></a>**Stator Teleop**: teleoperation console and retargeting layer with a PICO and Manus profile for dual-arm robots with Wuji Hand 2 | `TRON2` | [YAnG-0419](https://github.com/YAnG-0419) | 2026 | [code](https://github.com/YAnG-0419/skydivo-teleop) |
| <a id="p-tron2-pose-studio"></a>**Tron2 GUI**: browser workspace for dual-arm path planning, fixed and mobile robot control, and Isaac Lab tasks | `TRON2` | [bcTiann](https://github.com/bcTiann) | 2026 | [code](https://github.com/bcTiann/tron2-gui) |
| <a id="p-limx-oli-digital-twin"></a>**Oli Digital Twin**: ROS 2 node that mirrors the real robot in RViz2 and publishes joint states, IMU and TF from the low-level SDK | `Oli` | [t-spilker](https://github.com/t-spilker) | 2026 | [code](https://github.com/t-spilker/limx-oli-digital-twin) |
| <a id="p-tron1_ws"></a>**TRON1 Wheel-Foot ROS 2 Workspace**: runs the same controllers in MuJoCo and on the wheel-foot robot to compare model-based control with RL policies | `TRON1` | [Centro E. Piaggio, University of Pisa](https://github.com/CentroEPiaggio) | 2026 | [code](https://github.com/CentroEPiaggio/tron1_ws) |
| <a id="p-tron2_monitor"></a>**TRON2 Monitor**: ROS 2 monitoring and diagnostics with motion visualization, policy telemetry, state estimation and external-force monitoring | `TRON2` | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | [code](https://github.com/Matt14-mander/TRON2_Monitor) |
| <a id="p-tron1_ctrl_ros2"></a>**TRON1 ROS 2 Control**: ROS 2 control package that wraps the robot's WebSocket SDK | `TRON1` | [Turing-zero](https://github.com/Turing-zero) | 2026 | [code](https://github.com/Turing-zero/tron1_ctrl_ros2) |
| <a id="p-tron2_camera_calibration"></a>**TRON2 Camera Calibration**: calibration tools for the robot's head and wrist cameras | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/tron2_camera_calibration) |
| <a id="p-tron1_wheel_gui"></a>**TRON1 Wheel GUI**: Qt and ROS control panel that drives a real wheel-foot robot from a laptop | `TRON1` | [Yang Zhuqi](https://github.com/Y20-code-cpu) | 2026 | [code](https://github.com/Y20-code-cpu/tron1_wheel_gui) |
| <a id="p-wf_tron1b_deploy"></a>**Wheel-Foot Depth Policy Deploy**: sim-to-sim tests for depth-perceptive and blind wheel-foot policies, with Docker and ROS | `TRON1` | [Leixin Chang](https://github.com/Leixinjonaschang) | 2026 | [code](https://github.com/Leixinjonaschang/wf_tron1b_deploy) |
| <a id="p-tron_deploy"></a>**TRON Deploy for Windows**: installs the point-foot SDK and runs policies from a Windows 11 laptop | `TRON1` | [candi4](https://github.com/candi4) | 2026 | [code](https://github.com/candi4/Tron_Deploy) |
| <a id="p-multi-robot-camera-collector"></a>**Multi-Robot Camera Collector**: switches between several robots' cameras and saves frames by task stage for data collection (Chinese) | `TRON1` `TRON2` | [oalaaCN](https://github.com/oalaaCN) | 2026 | [code](https://github.com/oalaaCN/multi_robot_camera_collector) |
| <a id="p-crl-humanoid-ros"></a>**CRL Humanoid ROS**: ETH Zurich ROS 2 framework for simulation, hardware control and RL controllers, supporting G1 and TRON1 | `TRON1`&nbsp;<sub>multi-robot</sub> | [Jin Cheng (ETH Zurich CRL)](https://github.com/catachiii) | 2025 | [code](https://github.com/catachiii/crl-humanoid-ros) |
| <a id="p-websocket_ros"></a>**TRON1 WebSocket-ROS Bridge**: Docker bridge from the robot's WebSocket API to ROS, with a fake robot for testing without hardware | `TRON1` | [daweidavidwang](https://github.com/daweidavidwang) | 2025 | [code](https://github.com/daweidavidwang/websocket_ros) |

### Models & motion data

| Project | Robot | Author / Org | Year | Links |
|---|---|---|---|---|
| <a id="p-tron2-wuji-urdf"></a>**TRON2 with Wuji Hand 2 URDF**: standalone whole-robot URDF fitted with dual Wuji Hand 2.2 hands and wrist adapters, meshes included | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [code](https://github.com/zengxiong111/tron2-wuji-urdf) |
| <a id="p-rimkit"></a>**RIMKit**: contact-aware retargeting of human motion to 17 humanoid models, with this robot's model included | `Oli`&nbsp;<sub>multi-robot</sub> | [Taemoon Jeong](https://github.com/tmjeong1103) | 2026 | [code](https://github.com/tmjeong1103/RIMKit) |
| <a id="p-tron2_revo3_description"></a>**TRON2 with Revo3 Hands**: assembly models fitted with BrainCo Revo3 dexterous hands, ready for training | `TRON2` | [ENDLESS0321](https://github.com/ENDLESS0321) | 2026 | [code](https://github.com/ENDLESS0321/tron2_revo3_description) |
| <a id="p-limx-3d-measurement-workbench"></a>**LimX 3D Measurement Workbench**: web tool to browse TRON product models, locate parts and measure dimensions | `TRON1` `TRON2` | [voniu](https://github.com/voniu) | 2026 | [code](https://github.com/voniu/limx-3d-measurement-workbench) |

## Education & competitions

_17 entries: 2 papers · 14 code · 1 tutorial_

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-atec-2026-simulation-challenge"></a>**ATEC 2026 Simulation Challenge**: official starter code for the ATEC 2026 robot simulation challenge, with separate tracks per robot | `TRON1` `TRON2`&nbsp;*sim* | [ATEC](https://github.com/atecup) | 2026 | Code | [code](https://github.com/atecup/ATEC2026_Simulation_Challenge) |
| <a id="p-troncamp-2026-mani-solution"></a>**TRONCamp 2026 Mani Solution**: ACT policies for the four dual-arm tasks, with released checkpoints and demonstration data | `TRON2`&nbsp;*sim* | [han-xudong](https://github.com/han-xudong) | 2026 | Code | [code](https://github.com/han-xudong/troncamp-mani)&nbsp;·&nbsp;[model](https://huggingface.co/han-xudong/troncamp-mani-act)&nbsp;·&nbsp;[dataset](https://huggingface.co/datasets/han-xudong/troncamp-mani-dataset) |
| <a id="p-troncamp-2026-locomotion-solution"></a>**TRONCamp 2026 Locomotion Solution**: RL locomotion policy for the sole-foot TRON2 with locked arms, with released checkpoints | `TRON2`&nbsp;*sim* | [han-xudong](https://github.com/han-xudong) | 2026 | Code | [code](https://github.com/han-xudong/troncamp-locomotion)&nbsp;·&nbsp;[model](https://huggingface.co/han-xudong/troncamp-locomotion-rl) |
| <a id="p-openarm-mobile-manipulation-lab"></a>**OpenArm Mobile Manipulation Lab**: two-day MuJoCo and ROS 2 course: OpenArm on a biped or wheeled base, driven by language missions (Korean) | `TRON1`&nbsp;*sim* | [aha645](https://github.com/aha645) | 2026 | Code | [code](https://github.com/aha645/openarms_llm_ex) |
| <a id="p-limx-tron1-learning"></a>**LimX Tron1 Learning**: interactive guide that walks through Isaac Lab training step by step | `TRON1`&nbsp;*sim* | [jessiezhg](https://huggingface.co/jessiezhg) | 2026 | Tutorial | [tutorial](https://huggingface.co/spaces/jessiezhg/LimX-Tron1-Learning) |
| <a id="p-zetin-robocup-2026"></a>**Zetin RoboCup 2026**: walking, ball tracking and shooting for a sole-foot TRON1 soccer robot in Isaac Lab (Korean) | `TRON1`&nbsp;*sim* | [tae2yi](https://github.com/tae2yi) | 2026 | Code | [code](https://github.com/tae2yi/Zetin_Robocup2026) |
| <a id="p-conducting-evaluation-with-oli"></a>**Conducting Evaluation System**: music-conducting demonstration and scoring for teaching, shown on the Oli digital twin | `Oli`&nbsp;*sim* | Guangdong Peizheng College | 2026 | Paper | [paper](https://doi.org/10.1145/3806980.3807204) |
| <a id="p-every-embodied-troncamp-mani"></a>**Every Embodied: TRONCamp Mani**: Datawhale's open embodied-AI course, with a TRONCamp Mani chapter on TRON2 dual-arm tasks (Chinese) | `TRON2`&nbsp;*sim* | [Datawhale](https://github.com/datawhalechina) | 2026 | Code | [code](https://github.com/datawhalechina/every-embodied/tree/main/15-Challenge%E7%AB%9E%E8%B5%9B/TRONCamp-Mani) |
| <a id="p-atec2026-logic-tars"></a>**ATEC 2026 Wheel-Legged Entry**: a team's RL training and simulation deployment for the ATEC 2026 challenge | `TRON1` `TRON2`&nbsp;*sim* | [Logic-TARS](https://github.com/Logic-TARS) | 2026 | Code | [code](https://github.com/Logic-TARS/ATEC2026) |
| <a id="p-zetin-robocup-control"></a>**Zetin RoboCup Control**: match code for RoboCup 2026: a TRON1 lower body with a team-built upper body and camera (Korean) | `TRON1` | [newb-ops (UOS ZETIN)](https://github.com/newb-ops) | 2026 | Code | [code](https://github.com/newb-ops/robocup-control-portfolio) |
| <a id="p-troncamp-mani-24zlha"></a>**TRONCamp Mani Solution 24ZlhA**: ACT with hard-example mining and multi-GPU training, with a technical report; T4 scored 79/100 online | `TRON2`&nbsp;*sim* | [upset666](https://github.com/upset666) | 2026 | Code | [code](https://github.com/upset666/troncamp-mani-24ZlhA) |
| <a id="p-troncamp-mani-act-dp"></a>**TRONCamp Mani ACT + Diffusion Policy**: ACT for T1 to T3 and Diffusion Policy for the three-bowl stacking task, with a design document (Chinese) | `TRON2`&nbsp;*sim* | [irvingskr](https://github.com/irvingskr) | 2026 | Code | [code](https://github.com/irvingskr/troncamp-mani) |
| <a id="p-troncamp-mani-sormaker"></a>**TRONCamp Mani Solution SORMaker**: unified ACT training and deployment for all four tasks, with rollout videos of the T3 and T4 policies | `TRON2`&nbsp;*sim* | [SORMaker](https://github.com/SORMaker) | 2026 | Code | [code](https://github.com/SORMaker/troncamp-mani) |
| <a id="p-hands-on-embodied-ai"></a>**Hands-on Embodied AI**: open course from algorithms to real robots, including outdoor GNSS and Nav2 navigation (Chinese) | `TRON1` | [WHU BRAIN Lab](https://github.com/Whu-BrainLab) | 2025 | Code | [code](https://github.com/Whu-BrainLab/Embodied-AI-Tutorial)&nbsp;·&nbsp;[tutorial (zh)](https://mp.weixin.qq.com/s/YLKVi09hgImSuWUr_S6gJA) |
| <a id="p-canton-tower-robot-climbing-challenge"></a>**Canton Tower Robot Climbing Challenge**: Oli won the stair-climbing championship and best precision control award using the FastStair method | `Oli` | LimX | 2025 | Paper | [paper](https://arxiv.org/abs/2601.10365)&nbsp;·&nbsp;[result (zh)](https://www.sfccn.com/2026/1-1/5NMDE0NzNfMjA5MzM5NA.html) |
| <a id="p-rl-bipedal-locomotion"></a>**RL Bipedal Locomotion**: SUSTech ACR2025 course project: Isaac Lab training, play and deployment | `TRON1`&nbsp;*sim* | [81578823 (SUSTech)](https://github.com/81578823) | 2025 | Code | [code](https://github.com/81578823/RL_bipedal_locomotion_Isaaclab) |
| <a id="p-pointfootgym"></a>**pointfootGym**: Isaac Gym and legged_gym template for training point-foot robots, from SUSTech CLEAR Lab | `TRON1`&nbsp;*sim* | [Haokai Su (SUSTech CLEAR Lab)](https://github.com/SuDaxia-kai) | 2024 | Code | [code](https://github.com/SuDaxia-kai/pointfootGym) |

## Industry deployments

_17 entries in 2 groups_

Company open source and public recognition that involve LimX robots, each with a link to its source. Each description summarizes what the linked source says. It is not a statement by LimX Dynamics about a commercial relationship, and a listing does not mean that LimX endorses the company or product.

### Open source from companies

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-asimov-sim"></a>**Asimov Sim**: open-source browser simulator with walking policies for Oli and Luna alongside four other humanoids | `Oli` `Luna`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [ROBOT LTD](https://github.com/robot-ltd) | 2026 | Code | [project](https://AsimovSim.com)&nbsp;·&nbsp;[code](https://github.com/robot-ltd/asimov-sim) |
| <a id="p-versal"></a>**Versal**: cross-embodiment manipulation model, evaluated zero-shot on 22 real-world tasks | `TRON2`&nbsp;<sub>multi-robot</sub> | [LatentVerse](https://latentversetech.com) | 2026 | Code | [code](https://github.com/LatentVerseTech/Versal)&nbsp;·&nbsp;[model](https://huggingface.co/LatentVerseTech/versal9b)&nbsp;·&nbsp;[report](https://latentversetech.com/assets/docs/versal_technical_report.pdf) |
| <a id="p-xense-openpi-for-tron2"></a>**Xense OpenPI**: Pi0.5 training configs and real-time inference for dual-arm manipulation | `TRON2` | [Xense Robotics](https://github.com/XenseRobotics-AI) | 2026 | Code | [code](https://github.com/XenseRobotics-AI/xense-openpi) |
| <a id="p-crest-tron2-description"></a>**TRON2 Description, Crest edition**: robot models adjusted for a wrist camera mount on the SFYG arm | `TRON2` | [Crest Robotics](https://github.com/Crest-Robotics) | 2026 | Code | [code](https://github.com/Crest-Robotics/tron2-robot-description) |
| <a id="p-artefacts-tron1-nav2-newton"></a>**TRON1 Nav2 in Newton**: Nav2 route-following tests in the Newton physics simulator | `TRON1`&nbsp;*sim* | [Artefacts](https://github.com/art-e-fact) | 2026 | Code | [code](https://github.com/art-e-fact/tron-navigation-demo) |
| <a id="p-xense-pico4-teleoperator"></a>**LeRobot Pico4 Teleoperator**: PICO 4 bimanual teleoperation plugin for LeRobot, with TRON2 support | `TRON2` | [Xense Robotics](https://github.com/XenseRobotics-AI) | 2026 | Code | [code](https://github.com/XenseRobotics-AI/lerobot-teleoperator-pico4) |
| <a id="p-safesentinel-sonic-for-oli"></a>**SONIC Training for Oli**: GEAR-SONIC whole-body control on the 31-DoF model, with PICO VR teleoperation | `Oli`&nbsp;*sim* | [SafeSentinel](https://github.com/safe-sentinel-co) | 2026 | Code | [code](https://github.com/safe-sentinel-co/hu_d04_sonic_setup) |
| <a id="p-anima-ros2-sim-net"></a>**ANIMA ROS 2 Simulation Network**: ROS 2 and Gazebo simulation stack that ships a TRON1 biped | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [RobotFlow Labs](https://github.com/RobotFlow-Labs) | 2026 | Code | [code](https://github.com/RobotFlow-Labs/anima-ros2-sim-net) |
| <a id="p-artefacts-tron1-workspace"></a>**TRON1 Artefacts Workspace**: ROS 2 and Gazebo demo with the Artefacts robot-testing platform | `TRON1`&nbsp;*sim* | [Artefacts](https://github.com/art-e-fact) | 2026 | Code | [code](https://github.com/art-e-fact/tron1-artefacts) |
| <a id="p-openmind-om1-sim"></a>**OM-sim**: Isaac Sim setup for the OM1 robot OS, with wheel-foot TRON1 next to Go2 and G1 | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [OpenMind](https://github.com/OpenMind) | 2026 | Code | [code](https://github.com/OpenMind/OM-sim) |
| <a id="p-phanthy-motus-driver"></a>**Phanthy Motus Drivers**: hardware drivers for 4Paradigm's Phanthy Motus embodied AI platform, TRON2 dual-arm and wheel-legged forms included | `TRON2`&nbsp;<sub>multi-robot</sub> | [4Paradigm](https://github.com/4paradigm) | 2026 | Code | [code](https://github.com/4paradigm/phanthymotus-driver) |
| <a id="p-xense-tron2-pnp-dataset"></a>**Xense TRON2 Pick-and-Place Dataset**: 115 teleoperated episodes with tactile video, also republished by Voxel51 in FiftyOne format | `TRON2` | [Xense Robotics](https://huggingface.co/Xense) | 2026 | Code | [dataset](https://huggingface.co/datasets/Xense/tron2rt-pnp-0918)&nbsp;·&nbsp;[dataset (Voxel51)](https://huggingface.co/datasets/Voxel51/xense-tron2rt-pnp-115ep) |
| <a id="p-anima-ros2-bridge"></a>**ANIMA ROS 2 Bridge**: DDS and WebSocket bridge from AI agents to ROS 2 robots; detects LimX robots and ships TRON1 models | `TRON1`&nbsp;*sim*&nbsp;<sub>multi-robot</sub> | [RobotFlow Labs](https://github.com/RobotFlow-Labs) | 2026 | Code | [code](https://github.com/RobotFlow-Labs/anima-ros2-bridge) |
| <a id="p-cmriat-citadel"></a>**Citadel**: robot data pipeline that converts HDF5 recordings to LeRobot v2.1, with TRON2 episodes as its worked example | `TRON2`&nbsp;<sub>multi-robot</sub> | [China Merchants Research Institute of Advanced Technology](https://github.com/cmriat) | 2026 | Code | [code](https://github.com/cmriat/Citadel) |
| <a id="p-openmind-brainpack"></a>**OpenMind BrainPack**: modular compute and development backpack integrated with TRON1, Unitree G1 and Go2 | `TRON1`&nbsp;<sub>multi-robot</sub> | [OpenMind](https://github.com/OpenMind) | 2025 | Code | [code](https://github.com/OpenMind/brainpack) |

### Awards & recognition

| Project | Robot | Author / Org | Year | Type | Links |
|---|---|---|---|---|---|
| <a id="p-ieee-spectrum-robot-of-the-month-tron1"></a>**IEEE Spectrum Robot of the Month**: TRON1 featured as Robot of the Month in IEEE Spectrum magazine | `TRON1` | IEEE Spectrum | 2026 | News | [news](https://doi.org/10.1109/MSPEC.2026.11595926) |
| <a id="p-rbr50-2025-tron1"></a>**RBR50 Robotics Innovation Awards 2025**: TRON1 recognized as a multi-modal biped R&D platform | `TRON1` | The Robot Report | 2025 | News | [result](https://www.therobotreport.com/rbr50-company-2025/tron-1-multi-modal-biped-offers-a-unique-rd-platform/) |

## By robot

Each robot has its own page with every entry that uses it: [TRON1](robots/TRON1.md) · [TRON2](robots/TRON2.md) · [Oli](robots/Oli.md) · [Luna](robots/Luna.md)

Entries per robot and section:

| Robot | Total | Locomotion | Perception | Manipulation | Embodied AI | Tools | Education | Industry |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [`TRON1`](robots/TRON1.md) | **93** | 35 | 13 | 6 | 1 | 21 | 9 | 8 |
| [`TRON2`](robots/TRON2.md) | **46** | 2 |  | 3 | 11 | 15 | 8 | 7 |
| [`Oli`](robots/Oli.md) | **36** | 21 |  | 3 | 3 | 5 | 2 | 2 |
| [`Luna`](robots/Luna.md) | **4** | 3 |  |  |  |  |  | 1 |

## Contributing

Self-nominations and suggestions are welcome: [open a pull request](https://github.com/limxdynamics/awesome-limx/edit/main/README.md), [fill the submission form](https://github.com/limxdynamics/awesome-limx/issues/new?template=add-project.yml), or email [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com). See [CONTRIBUTING.md](CONTRIBUTING.md) for the criteria. Entries are sorted by year, newest first, within each section; the Type column says what a reader gets: something to run (**Code**), something to follow (**Tutorial**), something to read (**Paper**), or a media report or announcement (**News**).

A listing is not an endorsement, and all rights stay with the owners. Owners can ask to be removed at any time, for any reason.

For partnership and procurement inquiries, contact [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com).


## About this list

It compiles publicly available information about work that uses LimX robots, with a link to each original source. A listing is not an endorsement or certification by LimX Dynamics, and it is not a statement by LimX about any business relationship. Third-party projects, papers, names and media belong to their owners and stay under their own licenses. Industry entries only summarize what the linked public source reports. To correct or remove an entry, email [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com).

## License

This list is released under [CC0 1.0](LICENSE). Linked projects keep their own licenses.
