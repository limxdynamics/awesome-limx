<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner_ja_dark_transparent.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner_ja.png">
    <img src="assets/banner_ja.png" alt="Awesome LimX" width="720">
  </picture>
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README_cn.md">中文</a> | <b>日本語</b> | <a href="README_ko.md">한국어</a>
</p>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-2f6feb" alt="License: CC0-1.0"></a>
  <a href="https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png"><img src="https://img.shields.io/badge/WeChat-Developer%20Community-07C160?logo=wechat&logoColor=white" alt="WeChat Community"></a>
</p>

> **LimX のロボットでみんなは何を作ったのか？** チューリッヒ工科大学は TRON1 でまばらな足場を軽快に歩かせ、上海大学は車輪脚型 TRON1 に視覚なしで階段を登らせ、ある開発者はローカルの視覚言語モデルでシミュレーション内の TRON2 にピック＆プレースを指示しています。LimX のロボットと LimX SDK にまつわるプロジェクトを 100 件以上収録しています。多くはオープンソースコードあり。論文、コード、データセット、チュートリアル、大会結果、企業のオープンソースを含みます。LimX 公式のリリースは [GitHub](https://github.com/limxdynamics) と [Hugging Face](https://huggingface.co/limxdynamics) にあります。

<p align="center">
  <a href="https://limxdynamics.github.io/awesome-limx/#lang=ja"><img src="https://img.shields.io/badge/%E3%82%AE%E3%83%A3%E3%83%A9%E3%83%AA%E3%83%BC%E3%82%92%E8%A6%8B%E3%82%8B-2f6feb?style=for-the-badge" alt="ギャラリーを見る"></a>&nbsp;
  <a href="https://github.com/limxdynamics/awesome-limx/issues/new?template=add-project.yml"><img src="https://img.shields.io/badge/%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%82%92%E6%8A%95%E7%A8%BF-e8710a?style=for-the-badge" alt="プロジェクトを投稿"></a>
  <br>
  <sub>掲載内容はすべて公開情報に基づくもので、LimX Dynamics による推奨を意味するものではありません · <a href="#このリストについて">このリストについて</a></sub>
</p>

<div align="center">

**機種から探す**

| [**TRON1**](robots/TRON1_ja.md) | [**TRON2**](robots/TRON2_ja.md) | [**Oli**](robots/Oli_ja.md) | [**Luna**](robots/Luna_ja.md) |
|:---:|:---:|:---:|:---:|
| 93&nbsp;件 | 46&nbsp;件 | 36&nbsp;件 | 4&nbsp;件 |

</div>

## 目次

- [はじめる前に](#はじめる前に)
- [移動と全身制御](#移動と全身制御) — 57
  - [地形と知覚ロコモーション](#地形と知覚ロコモーション)
  - [強化学習の訓練と実機転移](#強化学習の訓練と実機転移)
  - [モデルベース制御](#モデルベース制御)
  - [モーショントラッキングとリターゲティング](#モーショントラッキングとリターゲティング)
- [知覚とナビゲーション](#知覚とナビゲーション) — 13
- [マニピュレーション](#マニピュレーション) — 11
- [エンボディドAI](#エンボディドai) — 15
- [ツール、シミュレーション、SDK](#ツールシミュレーションsdk) — 36
  - [学習フレームワーク](#学習フレームワーク)
  - [シミュレーションと環境](#シミュレーションと環境)
  - [デプロイと制御](#デプロイと制御)
  - [モデルとモーションデータ](#モデルとモーションデータ)
- [教育と競技会](#教育と競技会) — 17
- [産業応用](#産業応用) — 17
  - [企業のオープンソース](#企業のオープンソース)
  - [受賞と評価](#受賞と評価)
- [機種別](#機種別)
- [コントリビュート](#コントリビュート)

<sub>**コード** すぐ動かせる · **チュートリアル** 手順に沿って学べる · **論文** 読むもの · **報道** メディア報道や発表 · *sim* シミュレーションでのみ示された成果、それ以外は実機で動作 · **—** 特定の機種に限らない · **複数機種** 汎用プロジェクト、LimX のロボットは対応機種の一つ</sub>

## はじめる前に

以下の成果はすべて同じ 4 ステップの上に成り立っています。初めての方は順番に進めてください。ここに挙げたのは LimX 公式のリポジトリで、コミュニティのプロジェクトではありません。

> **インストール前にブラウザで試す：**公式のポリシーとモーションを Hugging Face Spaces 上でそのまま動かせます — [TRON1 Teleop](https://huggingface.co/spaces/limxdynamics/tron1-teleop) · [TRON2 Teleop](https://huggingface.co/spaces/limxdynamics/tron2-teleop) · [Oli Teleop](https://huggingface.co/spaces/limxdynamics/oli-teleop) · [Luna Viewer](https://huggingface.co/spaces/limxdynamics/luna-viewer)。

| ステップ | 必要なもの | 入手先 |
|---|---|---|
| **1 · モデル** | URDF、MJCF、USD | [TRON1](https://github.com/limxdynamics/tron1-robot-description) · [TRON2](https://github.com/limxdynamics/tron2-robot-description) · [Oli](https://github.com/limxdynamics/humanoid-description) · [Luna](https://github.com/limxdynamics/luna-description) |
| **2 · インターフェース** | 低レベル運動 SDK、ROS 2 | [limxsdk-lowlevel](https://github.com/limxdynamics/limxsdk-lowlevel)（全機種共通） |
| **3 · 学習** | Isaac Lab / Isaac Gym で強化学習 | [TRON1](https://github.com/limxdynamics/tron1-rl-isaaclab) · [TRON2](https://github.com/limxdynamics/tron2_rl_lab) · [Oli](https://github.com/limxdynamics/humanoid-rl-isaaclab) · [Luna](https://github.com/limxdynamics/luna-beyondmimic) |
| ↳&nbsp;検証 | MuJoCo で sim-to-sim | [TRON1](https://github.com/limxdynamics/tron1-mujoco-sim) · [TRON2](https://github.com/limxdynamics/tron2_mujoco_sim) · [Oli](https://github.com/limxdynamics/humanoid-mujoco-sim) |
| ↳&nbsp;マニピュレーション | TRON2 の Pi0.5 | [tron2_openpi](https://github.com/limxdynamics/tron2_openpi) · [無料データセット](https://huggingface.co/collections/limxdynamics/tron-2-6aec3c3c438b8efca8e1fb83) |
| **4 · デプロイ** | ONNX ランタイム、ROS 2、C++ | [TRON1](https://github.com/limxdynamics/tron1-rl-deploy-python) · [TRON2](https://github.com/limxdynamics/tron2_rl_deploy_python) · [Oli](https://github.com/limxdynamics/humanoid-rl-deploy-python) |
| ↳&nbsp;学習済みポリシー | ONNX、Hugging Face で公開 | [TRON1](https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies) · [TRON2](https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies) · [Oli](https://huggingface.co/limxdynamics/oli-rl-policies) |

## 移動と全身制御

_57 件（4 グループ）：論文 20 · コード 37_

### 地形と知覚ロコモーション

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-tgi-on-eden"></a>**TGI on Eden**：Terrain-Grounded Imagination を Eden と Genesis に移植し、AMD GPU で階段と不整地の歩行を実現 | `Oli`&nbsp;*sim* | [MertEcevit-ops](https://github.com/MertEcevit-ops) | 2026 | コード | [コード](https://github.com/MertEcevit-ops/terrain-grounded-imagination) |
| <a id="p-ga-phl-reproduction"></a>**GA-PHL Reproduction**：GA-PHL の地形 U-Net と歩行ポリシーを再現し、2 秒の地形メモリ拡張を追加 | `Oli`&nbsp;*sim* | [oimran99](https://github.com/oimran99) | 2026 | コード | [コード](https://github.com/oimran99/reproduction-locomotion) |
| <a id="p-tron2a-perceptive-deploy"></a>**TRON2A Perceptive Deploy**：公式のデプロイ構成にホイールフット向けの深度カメラ地形コントローラーを追加し、MuJoCo で階段・隙間・バーを通過 | `TRON2`&nbsp;*sim* | [Lkaho](https://github.com/Lkaho) | 2026 | コード | [コード](https://github.com/Lkaho/tron2a-perceptive-deploy) |
| <a id="p-ame-2"></a>**AME-2**：注意機構による地図エンコーディングで、まばらな足場でも俊敏かつ汎用的な知覚ロコモーション | `TRON1`&nbsp;<sub>複数機種</sub> | [ETH Zurich RSL](https://rsl.ethz.ch) | 2026 | 論文 | [プロジェクト](https://sites.google.com/leggedrobotics.com/ame-2)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2601.08485) |
| <a id="p-faststair"></a>**FastStair**：モデルベースの足場計画と強化学習を組み合わせ、階段を駆け上がる | `Oli` | HIT, LimX et al. | 2026 | 論文 | [プロジェクト](https://npcliu.github.io/FastStair)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2601.10365)&nbsp;·&nbsp;[動画](https://youtu.be/SoLBK7VEGDo) |
| <a id="p-steppingstonelocomotion"></a>**SteppingStoneLocomotion**：三段階の PPO カリキュラムで飛び石を渡る：まずブラインド、次に深度視覚、最後に状態推定器 | `TRON1`&nbsp;*sim* | [Yiyou6](https://github.com/Yiyou6) | 2026 | コード | [コード](https://github.com/Yiyou6/SteppingStoneLocomotion)&nbsp;·&nbsp;[動画](https://www.youtube.com/watch?v=vs608-L7kl0) |
| <a id="p-height-adjustable-wheel-legged-rl"></a>**Height-Adjustable Wheel-Legged RL**：ホイールフット TRON1 での地形適応と車高調整 | `TRON1` | 桂林電子科技大学、上海交通大学、浙江大学 | 2026 | 論文 | [論文](https://doi.org/10.1109/amc67705.2026.11435832) |
| <a id="p-reference-guided-stair-climbing"></a>**Reference-Guided Stair Climbing**：参照軌道に導かれた強化学習でホイールフット TRON1 が階段を走破、学士論文 | `TRON1`&nbsp;*sim* | ウプサラ大学 | 2026 | 論文 | [論文](http://urn.kb.se/resolve?urn=urn:nbn:se:uu:diva-594330) |
| <a id="p-ame-locomotion-tron2a"></a>**AME Locomotion for TRON2A**：Isaac Lab での AME 再現に TRON2A 脚式環境を追加 | `TRON2`&nbsp;*sim* | [possibleustc](https://github.com/possibleustc) | 2026 | コード | [コード](https://github.com/possibleustc/AME_Locomotion) |
| <a id="p-offline-visual-encoder-biped"></a>**Offline Visual Encoder for Biped Locomotion**：深度から高さへのエンコーダをオフライン学習して固定し、視覚ベースの歩行を学習 | `TRON1` | 華中科技大学 | 2026 | 論文 | [論文](https://doi.org/10.1109/access.2026.3686506) |
| <a id="p-barlowwalk"></a>**BarlowWalk**：Barlow Twins による自己教師ありの地形表現で地形適応ロコモーション | `TRON1`&nbsp;*sim* | HIT Shenzhen | 2025 | 論文 | [論文](https://arxiv.org/abs/2508.00939) |
| <a id="p-ctbc"></a>**CTBC**：接触をきっかけに階段を登るブラインド手法、ホイール付き二足が指示軌道から学習 | `TRON1` | Shanghai University, COWAROBOT | 2025 | 論文 | [プロジェクト](https://ctbc-for-wheeled-bipedal-robots.github.io/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2509.02986) |
| <a id="p-ga-phl"></a>**GA-PHL**：足元の地形をリアルタイムに再構成し、歩容タイミングを適応させる知覚歩行 | `Oli` | USTC, LimX et al. | 2025 | 論文 | [プロジェクト](https://ga-phl.github.io/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2512.07464) |
| <a id="p-lipm-guided-rl"></a>**LIPM-Guided RL**：線形倒立振子モデルに基づく報酬で、屋外でも安定し外乱に強い知覚歩行 | `TRON1` | SUSTech CLEAR Lab, HKUST et al. | 2025 | 論文 | [論文](https://arxiv.org/abs/2509.09106) |

### 強化学習の訓練と実機転移

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-tron1-rl-getup"></a>**TRON1 RL Get-Up**：教師・生徒型の強化学習でホイールフットの転倒復帰ポリシーを学習し、ONNX を書き出して MuJoCo で検証 | `TRON1`&nbsp;*sim* | [shanzhetong](https://github.com/shanzhetong) | 2026 | コード | [コード](https://github.com/shanzhetong/tron1-rl-getup) |
| <a id="p-c3-lorm"></a>**C3-LoRM**：指令条件付き低ランク変調により、ホイール脚ロボットの走行・歩行・跳躍・不整地を一つの方策で実現、実機へゼロショット展開 | `TRON1` | HIT Shenzhen, Zhongguancun Academy | 2026 | 論文 | [論文](https://arxiv.org/abs/2612.11178) |
| <a id="p-hu-d03-rl-kaggle"></a>**HU_D03 RL on a Free GPU**：前世代 Oli モデル向けの歩行とモーショントラッキングのポリシー、Kaggle の無料 GPU を使い mjlab で学習 | `Oli`&nbsp;*sim* | [nht-cyb](https://github.com/nht-cyb) | 2026 | コード | [コード](https://github.com/nht-cyb/hu_d03_rl) |
| <a id="p-biped-rl-with-pathfinding"></a>**Biped RL with Pathfinding**：独自のゴールとそこへの経路探索を備えた Isaac Lab 学習環境 | `TRON1`&nbsp;*sim* | [shandilya1998](https://github.com/shandilya1998) | 2026 | コード | [コード](https://github.com/singhaman1750/biped-rl-isaaclab-iisc) |
| <a id="p-osram"></a>**OSRAM**：閉ループ系をオンラインでモデル化し、実機に残る追従誤差を補正 | `TRON1` | [Duke University](https://github.com/generalroboticslab) | 2026 | コード | [コード](https://github.com/generalroboticslab/OSRAM) |
| <a id="p-rl-tron1"></a>**TRON1 Teacher-Student RL**：ポイントフット版向けの教師・生徒構成による Isaac Lab 歩行学習 | `TRON1`&nbsp;*sim* | [Jiakang Ma](https://github.com/Jiakang-Ma) | 2026 | コード | [コード](https://github.com/Jiakang-Ma/rl-tron1) |
| <a id="p-tron1-sliding-analysis"></a>**TRON1 Sliding Analysis**：ホイールフットのポリシーがどの摩擦で横滑りし始めるかを、Isaac と MuJoCo で検証 | `TRON1`&nbsp;*sim* | [Shukashuki](https://github.com/Shukashuki) | 2026 | コード | [コード](https://github.com/Shukashuki/tron1-sliding-analysis) |
| <a id="p-vaps"></a>**VAPS**：宙返り中に続行・中止・安全な転倒を選び分け、実機で側方宙返りを実演 | `Oli`&nbsp;<sub>複数機種</sub> | TU Darmstadt, RIG, LimX et al. | 2026 | 論文 | [プロジェクト](https://vaps-r-al.github.io/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2610.01397) |
| <a id="p-wf_tron1a-stand-still-policy"></a>**Wheel-Foot TRON1 Stand-Still Policy**：RL の報酬を調整し、速度ゼロ指令でホイールフット機が流れずに静止するようにした | `TRON1`&nbsp;*sim* | [F-Morry](https://github.com/F-Morry) | 2026 | コード | [コード](https://github.com/F-Morry/limx_rl) |
| <a id="p-where-to-learn"></a>**Where-to-Learn**：解析的方策勾配で on-policy 強化学習の探索先を導く | `TRON1` | ZJU, SUSTech | 2026 | 論文 | [プロジェクト](https://wheretolearn.github.io)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2603.27317)&nbsp;·&nbsp;[動画](https://www.youtube.com/watch?v=DztdUyh_LVk) |
| <a id="p-zetin-tron1-deploy"></a>**Zetin TRON1 Deploy**：チームのポリシーを MuJoCo とポイントフット・ソールフット実機に展開 | `TRON1` | [Chanjun Lee (UOS Zetin)](https://github.com/chanjun-nyam) | 2026 | コード | [コード](https://github.com/chanjun-nyam/Zetin-Humanoid-RL-Deploy) |
| <a id="p-sf_tron-ext-estimator"></a>**Sole-Foot TRON1 Disturbance Estimator**：深度知覚型の残差ポリシーに履歴ベースの外乱推定器を追加 | `TRON1`&nbsp;*sim* | [EVENWaterOne](https://github.com/EVENWaterOne) | 2026 | コード | [コード](https://github.com/EVENWaterOne/SF_TRON_Ext-estimator) |
| <a id="p-imfs"></a>**IMFS**：世界モデルで足置き位置を計画し、ソールフット TRON1 が追従（Isaac Gym） | `TRON1`&nbsp;*sim* | [Fleming-Sung](https://github.com/Fleming-Sung) | 2026 | コード | [コード](https://github.com/Fleming-Sung/imfs) |
| <a id="p-shape-your-body"></a>**Shape Your Body**：50 種の脚式ロボットで価値勾配による設計探索、TRON1 には専用の学習設定がある | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [nico-bohlinger](https://github.com/nico-bohlinger) | 2026 | コード | [コード](https://github.com/nico-bohlinger/shape-your-body) |
| <a id="p-model-based-gait-planning-rl"></a>**Model-Based Gait Planning RL**：3D-LIPM の参照歩容で手調整の歩容報酬を置き換えて RL 学習 | `TRON1` | ハルビン工業大学 | 2026 | 論文 | [論文](https://doi.org/10.1016/j.birob.2026.100338) |
| <a id="p-him-pim-isaac-lab"></a>**HIM-PIM Isaac Lab**：Isaac Lab で HIM と PIM の歩行制御を比較、階段・斜面・外乱で検証 | `TRON1`&nbsp;*sim* | [DongyangLin](https://github.com/DongyangLin) | 2025 | コード | [コード](https://github.com/DongyangLin/HIM-PIM-isaaclab) |
| <a id="p-leggedrobotslab"></a>**LeggedRobotsLab**：Isaac Lab による歩行学習、MuJoCo の sim-to-sim と実機展開付き、Go1 と TRON1 に対応 | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [Guohua Zhang](https://github.com/guohua-zhang) | 2025 | コード | [コード](https://github.com/guohua-zhang/LeggedRobotsLab) |
| <a id="p-multi-loco"></a>**Multi-Loco**：1 つの拡散モデルのポリシーでポイントフットとホイールフットの両方を制御 | `TRON1`&nbsp;<sub>複数機種</sub> | SUSTech CLEAR Lab, Notre Dame, ZJUI, LimX | 2025 | コード | [プロジェクト](https://multi-loco.github.io)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2506.11470)&nbsp;·&nbsp;[コード](https://github.com/clearlab-sustech/multi_loco_isaacgym) |
| <a id="p-pvp"></a>**PvP**：固有感覚と特権状態の対比学習で、データ効率の高い全身制御 | `Oli` | PolyU, USTC et al. | 2025 | 論文 | [論文](https://arxiv.org/abs/2512.13093) |
| <a id="p-tron-camp-wheel-foot-deployment"></a>**TRON Camp Wheel-Foot Deployment**：TRON Camp 2025 向けにホイールフットのポリシーを調整し実機で動作 | `TRON1` | [Yitao Zeng](https://github.com/24zen0) | 2025 | コード | [コード](https://github.com/24zen0/Deployment_of_wheelfoot_tron) |
| <a id="p-ptrl"></a>**PTRL**：ロボット間で事前知識を転移して RL 学習時間を短縮、Go2 と TRON1 で実機検証 | `TRON1`&nbsp;<sub>複数機種</sub> | ハルビン工業大学（深圳）、蘇州大学 | 2025 | 論文 | [論文](https://arxiv.org/abs/2504.05629) |
| <a id="p-anybipe"></a>**AnyBipe**：言語モデルが二足ポリシーの報酬設計・学習・展開を導くエンドツーエンドの枠組み | `TRON1` | [SJTU](https://github.com/sjtu-mvasl-robotics) | 2024 | コード | [コード](https://github.com/sjtu-mvasl-robotics/AnyBipe) |

### モデルベース制御

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-learning-enhanced-pmp-mpc"></a>**Learning-Enhanced PMP-MPC**：ポントリャーギン最適化器と学習残差で重心 MPC を解き、MuJoCo で検証 | `TRON1`&nbsp;*sim* | [Markwcl2004](https://github.com/Markwcl2004) | 2026 | コード | [論文](https://doi.org/10.1109/ASCC70886.2026.11701800)&nbsp;·&nbsp;[コード](https://github.com/Markwcl2004/PMP_based_Bipedal_MPC) |
| <a id="p-whole-body-humanoid-mpc"></a>**Whole-Body Humanoid MPC**：人型の移動操作向け非線形全身 MPC、MuJoCo での 31 自由度 Oli の例付き | `Oli`&nbsp;*sim* | [Tianxing Liu](https://github.com/liuskywalkerjskd) | 2026 | コード | [コード](https://github.com/liuskywalkerjskd/humanoid_mpc) |
| <a id="p-power-bounded-inverted-pendulum"></a>**Power-Bounded Inverted Pendulum**：出力上限を考慮した二足の最高速度モデル、関節モーターのパラメータ再調整に使用 | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | 浙江大学 | 2026 | 論文 | [論文](https://doi.org/10.1007/s10409-026-25928-x) |
| <a id="p-hierarchical-nmpc-stsmc"></a>**Hierarchical NMPC + STSMC**：階層型非線形 MPC とスーパーツイスティング・スライディングモード制御、不確かさのあるホイールフット TRON1 向け | `TRON1`&nbsp;*sim* | [pjmcconnellogue](https://github.com/pjmcconnellogue) | 2026 | コード | [論文](https://doi.org/10.1002/rnc.70845)&nbsp;·&nbsp;[コード](https://github.com/pjmcconnellogue/Hierarchical-Nonlinear-MPC-and-Super-Twisting-Sliding-Mode-Control-for-a-Wheeled-Biped-Robot-) |
| <a id="p-two-wheeled-robot-lqr"></a>**Two-Wheeled Robot LQR**：ホイールフット TRON1 の LQR と全身制御、卒業研究プロジェクト | `TRON1`&nbsp;*sim* | [alpttex19](https://github.com/alpttex19) | 2025 | コード | [コード](https://github.com/alpttex19/Two_Wheeled_Robot_LQR) |
| <a id="p-bipedal-mpc"></a>**Bipedal MPC**：凸 MPC と全身制御による MuJoCo での歩行、ROS 2 ベース | `TRON1`&nbsp;*sim* | [SUSTech CLEAR Lab](https://github.com/clearlab-sustech) | 2024 | コード | [コード](https://github.com/clearlab-sustech/Bipedal_MPC) |

### モーショントラッキングとリターゲティング

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-emr"></a>**EMR**：人体モーションを 14 種の人形ロボットと 8 種のロボットハンドへ CPU 上でリターゲティングし、ストリーミング操作に対応 | `Oli`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | Southeast University, MBZUAI | 2026 | コード | [プロジェクト](https://rcl-robotics.github.io/emr-project/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2612.03948)&nbsp;·&nbsp;[コード](https://github.com/Beat-in-our-hearts/EMR) |
| <a id="p-canonmimic"></a>**CanonMimic**：15 種の人形ロボットで学習し、未見の 8 機種でゼロショット評価する汎用モーショントラッカー | `Oli` `Luna`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [seerier](https://github.com/seerier) | 2026 | コード | [プロジェクト](https://canonmimic.github.io)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2612.17317)&nbsp;·&nbsp;[コード](https://github.com/seerier/CanonMimic) |
| <a id="p-ura"></a>**URA**：数分間の実機ロールアウトで人形ロボットのモーショントラッカーを改善し、5 機種のプラットフォームで検証 | `Oli` | Galbot, Shandong University, HKU et al. | 2026 | 論文 | [プロジェクト](https://ura-humanoid.github.io/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2612.29055) |
| <a id="p-xretarget"></a>**XRetarget**：リンクの向きと足底接触タイミングを幾何制約の下で移し、6 種の人形ロボット間でモーションをリターゲティング | `Oli`&nbsp;*sim* | NUDT, HKU et al. | 2026 | 論文 | [プロジェクト](https://sakuborder.github.io/XRetarget/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2612.23821) |
| <a id="p-oli-ramwong"></a>**Oli Ramwong**：タイのラムウォン舞踊の動画を GVHMR と GMR で 31 関節の人形ロボットへリターゲティングする、Kaggle ノートブック付き | `Oli`&nbsp;*sim* | [supat-roong](https://github.com/supat-roong) | 2026 | コード | [コード](https://github.com/supat-roong/oli-ramwong-public) |
| <a id="p-tron1-learning-from-human"></a>**TRON1 Learning from Human**：CMU のモーションキャプチャから Isaac Sim でホイールフットのジャンプを学習し、同じポリシーをそのまま MuJoCo で実行 | `TRON1`&nbsp;*sim* | [Shukashuki](https://github.com/Shukashuki) | 2026 | コード | [コード](https://github.com/Shukashuki/tron1-learning-from-human) |
| <a id="p-any2any"></a>**Any2Any**：事前学習済みの全身モーショントラッキングを、少ない適応で新しいヒューマノイドへ移植 | `Oli` `Luna` | LimX | 2026 | コード | [論文](https://arxiv.org/abs/2605.23733)&nbsp;·&nbsp;[コード](https://github.com/Ming827/any2any_sonic2Oli) |
| <a id="p-chip-for-oli"></a>**CHIP for Oli**：適応コンプライアンス型モーショントラッキング CHIP の移植版、mjlab で学習 | `Oli`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | コード | [コード](https://github.com/Matt14-mander/chip-oli) |
| <a id="p-supermimic-for-oli"></a>**SuperMimic for Oli**：世界モデル型全身制御 SuperMimic の適用版、1 つのポリシーで 40 動作を追従 | `Oli`&nbsp;*sim* | [Tianxing Liu](https://github.com/liuskywalkerjskd) | 2026 | コード | [コード](https://github.com/liuskywalkerjskd/supermimic_oli) |
| <a id="p-tron1-wf-mimic"></a>**Wheel-Foot TRON1 Dance Mimic**：ホイールフット二足で人のダンスを模倣し、この形態でできる動作とできない動作を分析 | `TRON1`&nbsp;*sim* | [HUST-dolores](https://github.com/HUST-dolores) | 2026 | コード | [コード](https://github.com/HUST-dolores/tron1-wf-mimic) |
| <a id="p-robot-lab-srl-oli-mimic"></a>**Oli Mimic Tasks for robot_lab**：robot_lab の拡張、Isaac Lab に動作模倣の学習タスクを追加 | `Oli`&nbsp;*sim* | [song-hl](https://github.com/song-hl) | 2026 | コード | [コード](https://github.com/song-hl/robot_lab_srl) |
| <a id="p-robot-retargeter"></a>**Robot Retargeter**：SMPL-X や他ロボットの動作を人型にリターゲット、この機種の専用設定付き | `Oli`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [ccrpRepo](https://github.com/ccrpRepo) | 2026 | コード | [コード](https://github.com/ccrpRepo/robot_retargeter) |
| <a id="p-timo"></a>**Timo**：テキストから動作を生成する運動学を考慮したマルチモーダル拡散 Transformer、生成動作を Oli と Luna の実機で実行 | `Oli` `Luna` | LimX | 2026 | 論文 | [プロジェクト](https://kyfafyd.wang/projects/timo)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2609.30761) |
| <a id="p-hu-d03-rl-mjlab"></a>**Earlier-Generation Oli RL in mjlab**：HU_D03 モデル向けの歩行と動作模倣ポリシー、mjlab で学習（ベトナム語） | `Oli`&nbsp;*sim* | [KhanhPham248](https://github.com/KhanhPham248) | 2026 | コード | [コード](https://github.com/KhanhPham248/LimX_HU_D03_rl_mjlab) |
| <a id="p-multi-embodiment-retargeting"></a>**Multi-Embodiment Retargeting**：グラフ条件付き拡散モデルで、構造の異なるロボット間で同じ動作をリターゲット | `TRON1` `Oli`&nbsp;*sim* | SUSTech, HKUST et al. | 2025 | 論文 | [論文](https://arxiv.org/abs/2505.20857) |

## 知覚とナビゲーション

_13 件：論文 3 · コード 10_

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-robot-friendly-building-retrofit"></a>**Robot-Friendly Building Retrofit**：5 階建てのオフィスを改修し、TRON1・T300・Go2 が順に地図構築と運用を行えるようにする | `TRON1` | M3 Systems, Kyung Hee University | 2026 | 論文 | [論文](https://doi.org/10.7315/cde.2026.476) |
| <a id="p-tron1-ros-noetic-nav-locomotion-sim"></a>**TRON1 Noetic Navigation & Locomotion Sim**：ROS Noetic での 3D LiDAR SLAM、動的な歩行者回避ナビゲーション、ホイールフット強化学習ロコモーションのシミュレーション | `TRON1`&nbsp;*sim* | [lilivid](https://github.com/lilivid), Chongqing University | 2026 | コード | [コード](https://github.com/lilivid/tron1-ros-noetic-nav-locomotion-sim) |
| <a id="p-tron1_navrl"></a>**TRON1 NavRL**：Isaac Lab で上位のナビゲーションポリシーだけを RL で学習し、既存の歩容ポリシーを再利用（韓国語） | `TRON1`&nbsp;*sim* | [jongbob1918](https://github.com/jongbob1918) | 2026 | コード | [コード](https://github.com/jongbob1918/tron1_navrl) |
| <a id="p-tron1-multi-floor-navigation"></a>**TRON1 Multi-floor Navigation**：平地走行、フロア切り替え、階段走行を一つのミッションに統合（韓国語） | `TRON1` | [justpastmarch](https://github.com/justpastmarch) | 2026 | コード | [コード](https://github.com/justpastmarch/TRON1_multifloor-navigation) |
| <a id="p-geometric-candidate-modes"></a>**Geometric Candidate Modes**：マルチモーダルなデモからナビゲーションを学習、シミュレーションで学習したポリシーを TRON1 に転移 | `TRON1` | オハイオ州立大学 | 2026 | 論文 | [論文](https://arxiv.org/abs/2610.20241) |
| <a id="p-ros2_gnss_waypoint_nav"></a>**GNSS Waypoint Navigation**：RTK GNSS、MID360、Nav2 による地図不要の屋外ウェイポイントナビゲーション、TRON1 ベースブリッジ付き | `TRON1` | [武漢大学 BRAIN Lab](https://github.com/Whu-BrainLab) | 2026 | コード | [コード](https://github.com/Whu-BrainLab/ros2_gnss_waypoint_nav) |
| <a id="p-lightnav-0"></a>**LightNav-0**：VLM ベースのナビゲーションスタック、MPC 追従と Web パネル付き、Go2 と TRON1 に対応 | `TRON1`&nbsp;<sub>複数機種</sub> | [Light Origins](https://github.com/lightorigins) | 2026 | コード | [論文](https://arxiv.org/abs/2608.30935)&nbsp;·&nbsp;[コード](https://github.com/lightorigins/LightNav-0)&nbsp;·&nbsp;[モデル](https://huggingface.co/LightOriginsHQ/LightNav-0) |
| <a id="p-gps-tron1"></a>**GPS-TRON1**：GNSS と FAST-LIO の融合測位による屋外ウェイポイント走行、局所的な衝突回避付き | `TRON1` | [potatoHu-a](https://github.com/potatoHu-a) | 2026 | コード | [コード](https://github.com/potatoHu-a/GPS-TRON1) |
| <a id="p-wf_tron1a-lidar-navigation"></a>**Wheel-Foot TRON1 LiDAR Odometry**：2D LiDAR の RF2O オドメトリで、車輪の空転や引っかかり時の車輪オドメトリ誤差を補正 | `TRON1` | [F-Morry](https://github.com/F-Morry) | 2026 | コード | [コード](https://github.com/F-Morry/limx_ws) |
| <a id="p-tron-1-struzzo"></a>**TRON-1 Struzzo**：搭載した Jetson で自律走行するための Gazebo と ROS 2 環境 | `TRON1` | [enfff](https://github.com/enfff) | 2025 | コード | [コード](https://github.com/enfff/tron1-gazebo-ros2) |
| <a id="p-neupan-on-tron1"></a>**NeuPAN on TRON1**：A* による大域計画と NeuPAN のエンドツーエンド局所回避を組み合わせた ROS ナビゲーション | `TRON1` | [WikHClean](https://github.com/WikHClean) | 2025 | コード | [コード](https://github.com/WikHClean/-ROS1-NeuPAN-TRON1-) |
| <a id="p-3d-navigation-with-pct-planner"></a>**3D Navigation with PCT Planner**：Mid360 LiDAR と PCT プランナーで室内と階段を 3D ナビゲーション、実機で検証 | `TRON1` | [81578823](https://github.com/81578823) | 2025 | コード | [コード](https://github.com/81578823/3D_navigation_PCTplanner) |
| <a id="p-terrain-aware-lio-legged-wheel"></a>**Terrain-Aware LiDAR-Inertial Odometry**：地形を考慮した脚車輪ロボット向け LiDAR 慣性オドメトリ、ホイールフット TRON1 で屋外実験 | `TRON1` | 上海交通大学 | 2025 | 論文 | [論文](https://arxiv.org/abs/2509.26222) |

## マニピュレーション

_11 件：論文 5 · コード 6_

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-rapid"></a>**RAPID**：VLA・世界行動モデルなどブラックボックスの教師方策を小型の全身制御器に蒸留し、人による修正で仕上げる | `Oli` | HKU, LimX, TU Delft | 2026 | 論文 | [プロジェクト](https://song-kun.github.io/RAPID/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2611.41658) |
| <a id="p-cola-on-tron2"></a>**COLA on TRON2**：人とロボットの協調搬送 COLA を Unitree G1 から移植 | `TRON2`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | コード | [コード](https://github.com/Matt14-mander/COLA_TRON2) |
| <a id="p-holistic-loco-manipulation"></a>**Holistic Loco-Manipulation**：6 自由度の手先目標を、アーム付き TRON1 の脚と腕の動作に直接写像する RL 全身制御 | `TRON1` | ZJU-UIUC, LimX | 2026 | 論文 | [論文](https://arxiv.org/abs/2609.18930) |
| <a id="p-tron1-to-ur5e-bottle-transfer"></a>**TRON1-to-UR5e Bottle Transfer**：二足ロボットが瓶を受け渡し場所へ運び、UR5e アームが把持、MuJoCo で実装（韓国語） | `TRON1`&nbsp;*sim* | [Centaucyan](https://github.com/Centaucyan) | 2026 | コード | [コード](https://github.com/Centaucyan/Proj_Transferring_bottle_from_tron1_to_ur5e_in_mujoco_env) |
| <a id="p-cooperative-transportation"></a>**Cooperative Transportation**：2 台のロボットが 1 つの荷物を協調搬送、ホイールフット TRON1 と TRON2 の組に対応 | `TRON1` `TRON2`&nbsp;*sim* | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | コード | [コード (TRON1)](https://github.com/Matt14-mander/Multiple_Humanoid_Cooperative_Transportation)&nbsp;·&nbsp;[コード (TRON2)](https://github.com/Matt14-mander/tron2-cooperative-carrying) |
| <a id="p-cwi"></a>**CWI**：モーキャプと指令を組み合わせた複合全身模倣で、歩きながらの操作を実現 | `Oli` | LimX, HKU et al. | 2026 | 論文 | [プロジェクト](https://cwi-ral.github.io/CWI-RAL-Webpage/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2606.27676) |
| <a id="p-arm-tron"></a>**Arm-TRON**：3 種類の足先を換えられる片腕二足と、足先ごとの RL 全身制御 | `TRON1` | SUSTech, ZJU et al. | 2026 | 論文 | [論文](https://doi.org/10.1109/TMECH.2026.3727546) |
| <a id="p-mobile-pedipulation"></a>**Mobile Pedipulation**：階層型 NMPC でホイールフット TRON1 が車輪付きの脚で物体を押し動かす、RA-L | `TRON1` | ミシガン大学 | 2026 | 論文 | [論文](https://arxiv.org/abs/2606.19233) |
| <a id="p-tron2-vision-teleoperation"></a>**TRON2 Vision Teleoperation**：カメラで腕と手を追跡し、ORCA ハンド付き双腕ロボットを遠隔操作（スペイン語） | `TRON2`&nbsp;*sim* | [Aremanky](https://github.com/Aremanky) | 2026 | コード | [コード](https://github.com/Aremanky/Teleoperacion-tron-2) |
| <a id="p-umi-on-tron1"></a>**UMI on Tron1**：ARX5 アームで UMI の操作スキルを実機で実行 | `TRON1` | [Czy213hd](https://github.com/Czy213hd) | 2025 | コード | [コード](https://github.com/Czy213hd/umi-on-tron-lab) |
| <a id="p-quest-vr-teleop-for-oli"></a>**Quest VR Teleop for Oli**：Meta Quest で両腕・グリッパー・頭部を遠隔操作し、カメラ映像をヘッドセットに表示 | `Oli` | [MSTLE](https://github.com/MSTLE) | 2025 | コード | [コード](https://github.com/MSTLE/Limx_teleoperate-end_pose) |

## エンボディドAI

_15 件：論文 2 · コード 13_

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-tron2-blue-box-qr-scan-policy"></a>**TRON2 Blue-Box QR Scan Policy**：物品を仕分け、QR コードを読み取り、コンベヤーへ載せるための OpenPI Pi0.5 チェックポイント | `TRON2` | [voniu](https://huggingface.co/voniu) | 2026 | コード | [モデル](https://huggingface.co/voniu/tron2-blue-box-qr-scan-pi05) |
| <a id="p-fast-rua-tron2"></a>**Fast-RUA for TRON2**：Fast-RUA を双腕ロボットへ接続し、RGB-D 知覚、SAM3 セグメンテーション、運動ブリッジ、エピソード再生を追加 | `TRON2` | [bcTiann](https://github.com/bcTiann) | 2026 | コード | [コード](https://github.com/bcTiann/Fast-RUA-TRON2) |
| <a id="p-fast-rua-duplex-on-tron2"></a>**Fast-RUA Duplex on TRON2**：双腕のシミュレーション把持タスクで、モデル出力とロボット動作をオーバーラップさせる | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | コード | [コード](https://github.com/zengxiong111/Fast-RUA-Duplex-TRON2) |
| <a id="p-parallax"></a>**Parallax**：凍結した VLM を使う学習不要の視覚選択マニピュレーションハーネス、MuJoCo の双腕ロボットで評価 | `TRON2`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [trantor2nd](https://github.com/trantor2nd) | 2026 | コード | [コード](https://github.com/trantor2nd/Parallax) |
| <a id="p-oli-via"></a>**Oli Voice Interaction App**：搭載の Jetson Orin NX 上でオフライン音声対話、SDK の音声 API 経由で Whisper・ローカル LLM・Piper TTS を接続 | `Oli` | [VonBoltStudios](https://github.com/VonBoltStudios) | 2026 | コード | [コード](https://github.com/VonBoltStudios/oli-via) |
| <a id="p-tron1-hermes-agent"></a>**Tron 1 Hermes Agent**：Mac 上で動く自己改善型ローカル AI エージェントが MuJoCo でロボットを操作 | `TRON1`&nbsp;*sim* | [justinsuo](https://github.com/justinsuo) | 2026 | コード | [コード](https://github.com/justinsuo/tron1-hermes-agent) |
| <a id="p-agentic-locomanip"></a>**Agentic Loco-Manipulation**：ローカルの視覚言語モデルがロボットのツールを呼び出して移動とピック＆プレースを計画し、脚は公式の WF_TRON2A ポリシーで制御。無料の Kaggle ノートブックで実行可能 | `TRON2`&nbsp;*sim* | [supat-roong](https://github.com/supat-roong) | 2026 | コード | [コード](https://github.com/supat-roong/agentic-locomanip)&nbsp;·&nbsp;[ノートブック](https://www.kaggle.com/code/supatroongpraiwan/agentic-loco-manipulation-with-a-local-vlm) |
| <a id="p-cap-x-tron2"></a>**CaP-X-Tron2**：Code as Policies で LLM が Python を書き、DACH_TRON2A のグリッパーでキューブ持ち上げとピック＆プレースを実行。Web 評価画面つき | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | コード | [コード](https://github.com/zengxiong111/CaP-X-Tron2) |
| <a id="p-oli-voice-interaction"></a>**Oli Voice Interaction**：オフライン・オンライン音声認識、LLM 対話、動作指令を備えた ROS 2 音声システム | `Oli` | [zhilin2025](https://github.com/zhilin2025) | 2026 | コード | [コード](https://github.com/zhilin2025/oli_audio) |
| <a id="p-hwam"></a>**HWAM**：将来の状態と行動を同時に生成するヒューマノイド世界行動モデル | `Oli` | LimX | 2026 | 論文 | [プロジェクト](https://hwam.vercel.app/)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2610.12026) |
| <a id="p-acg-wam"></a>**ACG-WAM**：行動条件付きの幾何潜在表現を予測する世界行動モデル、多指ハンドで検証 | `TRON2` | BIT, LimX | 2026 | コード | [プロジェクト](https://RoboOpus.github.io/ACG-WAM)&nbsp;·&nbsp;[論文](https://arxiv.org/abs/2610.06965)&nbsp;·&nbsp;[コード](https://github.com/RoboOpus/ACG-WAM) |
| <a id="p-drifting-action-heads-for-gr00t-n17"></a>**GR00T Drifting Heads**：GR00T N1.7 の拡散アクションヘッドを 1 ステップの drifting ヘッドに置き換え、推論コストを削減 | `TRON2` | ZJU-UIUC, LimX | 2026 | 論文 | [論文](https://arxiv.org/abs/2609.18108) |
| <a id="p-tron2-garment-feeder"></a>**TRON2 Garment Feeder**：双腕で衣類を送り込むタスク向けに微調整した Pi0.5 ポリシー | `TRON2` | [voniu](https://huggingface.co/voniu) | 2026 | コード | [モデル](https://huggingface.co/voniu/tron2-garment-feeder-button-pi05) |
| <a id="p-tron2-lerobot-datasets"></a>**TRON2 LeRobot Datasets**：LeRobot 形式のピック＆プレース、衣類たたみ、注水データセットと、それで微調整した GR00T | `TRON2` | [trantor2nd](https://huggingface.co/trantor2nd) | 2026 | コード | [モデル](https://huggingface.co/models?author=trantor2nd&search=tron2)&nbsp;·&nbsp;[データセット](https://huggingface.co/datasets?author=trantor2nd&search=tron2) |
| <a id="p-troncamp-pi05-policies"></a>**TRONCamp Pi0.5 Policies**：TRONCamp の生け花と衣類たたみ課題向け Pi0.5 チェックポイント | `TRON2` | [toki1231](https://huggingface.co/toki1231) | 2026 | コード | [モデル](https://huggingface.co/toki1231) |

## ツール、シミュレーション、SDK

_ツール 36 件（4 グループ）_

### 学習フレームワーク

| プロジェクト | 機種 | 作者 / 組織 | 年 | リンク |
|---|---|---|---|---|
| <a id="p-rl-robot-lab"></a>**RL Robot Lab**：8 自由度の二足歩行カリキュラム、報酬ツール、実験追跡を備えたマルチロボット RL ラボ | `TRON1`&nbsp;<sub>複数機種</sub> | [frenb](https://github.com/frenb) | 2026 | [コード](https://github.com/frenb/rl-robotlab) |
| <a id="p-rapidwm-wheel-legged-rl"></a>**RapidWM Wheel-Legged RL**：ロボットごとの設定ファイルで動く世界モデル RL フレームワーク、ホイール脚 9 機種で検証（中国語） | `TRON1` `TRON2`&nbsp;<sub>複数機種</sub> | [RadiantForever](https://github.com/RadiantForever) | 2026 | [プロジェクト](https://radiantforever.github.io/RapidWM_WheelLeg_RL/)&nbsp;·&nbsp;[コード](https://github.com/RadiantForever/RapidWM_WheelLeg_RL) |
| <a id="p-eden"></a>**Eden**：エージェントネイティブなロボット学習フレームワーク。Oli の学習タスク、歩行ポリシー、リターゲティングと LimX SDK による実機デプロイを搭載 | `Oli`&nbsp;<sub>複数機種</sub> | [embodied-ai-nexus](https://github.com/embodied-ai-nexus) | 2026 | [コード](https://github.com/embodied-ai-nexus/Eden)&nbsp;·&nbsp;[データセット](https://huggingface.co/datasets/Kashu7100/eden_assets/tree/main/humanoids/limx_oli) |
| <a id="p-tron1-rl-mjlab"></a>**TRON1 RL on mjlab**：mjlab でホイールフット歩行を学習し ONNX を出力 | `TRON1` | [Xinchen Yao](https://github.com/hoscy) | 2025 | [コード](https://github.com/hoscy/tron1-rl-mjlab) |
| <a id="p-leggedgym-ex"></a>**LeggedGym-Ex**：Genesis、Isaac Gym、Isaac Sim 上の legged_gym | `TRON1`&nbsp;<sub>複数機種</sub> | [Yasen Jia](https://github.com/lupinjia) | 2024 | [コード](https://github.com/lupinjia/LeggedGym-Ex) |
| <a id="p-bipedal_locomotion_isaaclab"></a>**Bipedal Locomotion on Isaac Lab**：Isaac Lab で平地・不整地・階段の歩行を学習し、実機へ転移 | `TRON1` | [Andy-xiong6 (SUSTech)](https://github.com/Andy-xiong6) | 2024 | [コード](https://github.com/Andy-xiong6/bipedal_locomotion_isaaclab) |

### シミュレーションと環境

| プロジェクト | 機種 | 作者 / 組織 | 年 | リンク |
|---|---|---|---|---|
| <a id="p-tron2-dual-arm-sim-lab"></a>**TRON2 Dual-Arm Sim Lab**：MuJoCo で DACH の双腕と頭部の軌道追従を実行し、SDK の関節状態の順序とタイミングを検証（中国語） | `TRON2`&nbsp;*sim* | [wtgst1122](https://github.com/wtgst1122) | 2026 | [コード](https://github.com/wtgst1122/tron2-sim-lab) |
| <a id="p-roqsim"></a>**roqsim**：プラグイン駆動の MuJoCo シミュレーター、他のロボットに加え Oli 専用の歩行プラグイン・ポリシー・シーンを搭載 | `Oli`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [cps-test-lab](https://github.com/cps-test-lab) | 2026 | [コード](https://github.com/cps-test-lab/roqsim) |
| <a id="p-tron2-mani-sim"></a>**TRON2-Mani-Sim**：公式の双腕マニピュレーション制御器を QEMU 上で動かし、MoveJ・MoveL・Servo 指令で MuJoCo や Isaac Sim を駆動するシミュレーションブリッジ | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/tron2-mani-sim) |
| <a id="p-revobench-tron2"></a>**RevoBench-TRON2**：RevoBench 向けの TRON2 双腕 Revo3 ハンド構成。触覚センシングに対応し、Isaac Sim で 32 シーンを網羅 | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/revobench-tron2) |
| <a id="p-tron2-manipulation-isaac"></a>**TRON2 Manipulation in Isaac Sim**：公式の TRON2A 双腕マニピュレーション制御器を Isaac Sim のモーターシミュレーターで動かし、MuJoCo 版と比較検証 | `TRON2`&nbsp;*sim* | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/tron2_manipulation_isaac) |
| <a id="p-tron2-wuji-bag-replay"></a>**TRON2 Wuji Hand Replay**：記録したロボットと Wuji ハンドの軌道を Isaac Sim で再生 | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/tron2-wuji-bag-replay) |
| <a id="p-metalsim"></a>**MetalSim**：Apple シリコン向けシミュレーション・学習基盤、TRON1 専用モジュール付き：シミュレータ、制御器、実機ブリッジ | `TRON1`&nbsp;<sub>複数機種</sub> | [Aditya Pulipaka](https://github.com/pulipakaa24) | 2026 | [コード](https://github.com/pulipakaa24/MetalSim) |
| <a id="p-robot-sim-docker"></a>**Robot Sim Docker**：ROS 2 と LimX Gazebo、Isaac Lab、LeIsaac、MuJoCo を 1 台のホストでコンテナ実行 | `TRON1` | [Aklva](https://github.com/Aklva) | 2026 | [コード](https://github.com/Aklva/robot-sim-docker) |
| <a id="p-limx-robotics-mcp"></a>**LimX Robotics MCP Server**：AI エージェントが MuJoCo モデルの読み込み、関節制御、ポリシー実行を行える MCP サーバー | `TRON1` `Oli` | [sandraschi](https://github.com/sandraschi) | 2026 | [コード](https://github.com/sandraschi/limx-robotics-mcp) |
| <a id="p-tron_docker_sim"></a>**TRON Docker Sim**：ROS 2 の Gazebo シミュレーションをコンテナで動かし、GUI も転送 | `TRON1` | [The-RoboTUM](https://github.com/The-RoboTUM) | 2026 | [コード](https://github.com/The-RoboTUM/tron_docker_sim) |
| <a id="p-gewu-unity-rl-playground"></a>**Gewu (Unity RL Playground)**：Unity の強化学習プラットフォーム、TRON1 の歩行・走行・ジャンプのポリシー付き | `TRON1`&nbsp;<sub>複数機種</sub> | [loongOpen](https://github.com/loongOpen) | 2025 | [論文](https://arxiv.org/abs/2503.05146)&nbsp;·&nbsp;[コード](https://github.com/loongOpen/Unity-RL-Playground) |
| <a id="p-arc-bridge"></a>**ARC Bridge**：LCM でロボット制御器を MuJoCo シミュレータにつなぐブリッジ | `TRON1` | [UMich ARCaD Lab](https://github.com/ARCaD-Lab-UM) | 2024 | [コード](https://github.com/ARCaD-Lab-UM/arc-bridge) |

### デプロイと制御

| プロジェクト | 機種 | 作者 / 組織 | 年 | リンク |
|---|---|---|---|---|
| <a id="p-tenstorrent-p150-ports"></a>**Tenstorrent P150 Ports**：公式の PF_TRON1A と SF_TRON2A の移動ポリシーを Blackhole P150B 上のオフライン推論向けに移植 | `TRON1` `TRON2` | [Haverbex](https://huggingface.co/Haverbex) | 2026 | [モデル (TRON1)](https://huggingface.co/Haverbex/TRON1-PointFoot-P150)&nbsp;·&nbsp;[モデル (TRON2)](https://huggingface.co/Haverbex/TRON2-SoleFoot-P150) |
| <a id="p-stator-teleop"></a>**Stator Teleop**：PICO と Manus のプロファイルを備えた遠隔操作コンソールとリターゲティング層、Wuji Hand 2 付き双腕ロボットに対応 | `TRON2` | [YAnG-0419](https://github.com/YAnG-0419) | 2026 | [コード](https://github.com/YAnG-0419/skydivo-teleop) |
| <a id="p-tron2-pose-studio"></a>**Tron2 GUI**：双腕の経路計画、固定式・移動式ロボットの制御、Isaac Lab タスクをまとめたブラウザーワークスペース | `TRON2` | [bcTiann](https://github.com/bcTiann) | 2026 | [コード](https://github.com/bcTiann/tron2-gui) |
| <a id="p-limx-oli-digital-twin"></a>**Oli Digital Twin**：低レベル SDK から実機の状態を読み取り、RViz2 に表示して関節状態・IMU・TF を配信する ROS 2 デジタルツイン | `Oli` | [t-spilker](https://github.com/t-spilker) | 2026 | [コード](https://github.com/t-spilker/limx-oli-digital-twin) |
| <a id="p-tron1_ws"></a>**TRON1 Wheel-Foot ROS 2 Workspace**：同じ制御器を MuJoCo とホイールフット実機で動かし、モデルベース制御と強化学習方策を比較 | `TRON1` | [Centro E. Piaggio, University of Pisa](https://github.com/CentroEPiaggio) | 2026 | [コード](https://github.com/CentroEPiaggio/tron1_ws) |
| <a id="p-tron2_monitor"></a>**TRON2 Monitor**：動作の可視化、方策テレメトリ、状態推定、外力監視を備えた ROS 2 監視・診断フレームワーク | `TRON2` | [Matt14-mander](https://github.com/Matt14-mander) | 2026 | [コード](https://github.com/Matt14-mander/TRON2_Monitor) |
| <a id="p-tron1_ctrl_ros2"></a>**TRON1 ROS 2 Control**：ロボットの WebSocket SDK をラップした ROS 2 制御パッケージ | `TRON1` | [Turing-zero](https://github.com/Turing-zero) | 2026 | [コード](https://github.com/Turing-zero/tron1_ctrl_ros2) |
| <a id="p-tron2_camera_calibration"></a>**TRON2 Camera Calibration**：頭部と手首カメラのキャリブレーションツール | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/tron2_camera_calibration) |
| <a id="p-tron1_wheel_gui"></a>**TRON1 Wheel GUI**：Qt と ROS を組み合わせた操作パネルで、ノート PC からホイールフット実機を動かす | `TRON1` | [Yang Zhuqi](https://github.com/Y20-code-cpu) | 2026 | [コード](https://github.com/Y20-code-cpu/tron1_wheel_gui) |
| <a id="p-wf_tron1b_deploy"></a>**Wheel-Foot Depth Policy Deploy**：深度知覚型と非知覚型のホイールフットポリシーを Docker と ROS で sim-to-sim 検証 | `TRON1` | [Leixin Chang](https://github.com/Leixinjonaschang) | 2026 | [コード](https://github.com/Leixinjonaschang/wf_tron1b_deploy) |
| <a id="p-tron_deploy"></a>**TRON Deploy for Windows**：Windows 11 ノートにポイントフット SDK を入れてポリシーを実行 | `TRON1` | [candi4](https://github.com/candi4) | 2026 | [コード](https://github.com/candi4/Tron_Deploy) |
| <a id="p-multi-robot-camera-collector"></a>**Multi-Robot Camera Collector**：複数ロボットのカメラを切り替え、タスク段階ごとに画像を保存してデータ収集（中国語） | `TRON1` `TRON2` | [oalaaCN](https://github.com/oalaaCN) | 2026 | [コード](https://github.com/oalaaCN/multi_robot_camera_collector) |
| <a id="p-crl-humanoid-ros"></a>**CRL Humanoid ROS**：ETH チューリッヒの ROS 2 フレームワーク、シミュレーション・実機制御・RL 制御器を含み G1 と TRON1 に対応 | `TRON1`&nbsp;<sub>複数機種</sub> | [Jin Cheng (ETH Zurich CRL)](https://github.com/catachiii) | 2025 | [コード](https://github.com/catachiii/crl-humanoid-ros) |
| <a id="p-websocket_ros"></a>**TRON1 WebSocket-ROS Bridge**：ロボットの WebSocket API を ROS へつなぐ Docker ブリッジ、実機なしで試せる疑似ロボット付き | `TRON1` | [daweidavidwang](https://github.com/daweidavidwang) | 2025 | [コード](https://github.com/daweidavidwang/websocket_ros) |

### モデルとモーションデータ

| プロジェクト | 機種 | 作者 / 組織 | 年 | リンク |
|---|---|---|---|---|
| <a id="p-tron2-wuji-urdf"></a>**TRON2 with Wuji Hand 2 URDF**：Wuji Hand 2.2 両手と手首アダプターを組み付けた単体のロボット全体 URDF、メッシュ同梱 | `TRON2` | [zengxiong111](https://github.com/zengxiong111) | 2026 | [コード](https://github.com/zengxiong111/tron2-wuji-urdf) |
| <a id="p-rimkit"></a>**RIMKit**：接触を考慮した人の動作のリターゲット、17 機種に対応しこの機種のモデルを同梱 | `Oli`&nbsp;<sub>複数機種</sub> | [Taemoon Jeong](https://github.com/tmjeong1103) | 2026 | [コード](https://github.com/tmjeong1103/RIMKit) |
| <a id="p-tron2_revo3_description"></a>**TRON2 with Revo3 Hands**：BrainCo Revo3 ハンドを装着した組立モデル、学習にそのまま使える | `TRON2` | [ENDLESS0321](https://github.com/ENDLESS0321) | 2026 | [コード](https://github.com/ENDLESS0321/tron2_revo3_description) |
| <a id="p-limx-3d-measurement-workbench"></a>**LimX 3D Measurement Workbench**：TRON 製品モデルを閲覧し、部品を探して寸法を測る Web ツール | `TRON1` `TRON2` | [voniu](https://github.com/voniu) | 2026 | [コード](https://github.com/voniu/limx-3d-measurement-workbench) |

## 教育と競技会

_17 件：論文 2 · コード 14 · チュートリアル 1_

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-atec-2026-simulation-challenge"></a>**ATEC 2026 Simulation Challenge**：ATEC 2026 ロボットシミュレーションチャレンジの公式スターターコード、機種ごとに部門あり | `TRON1` `TRON2`&nbsp;*sim* | [ATEC](https://github.com/atecup) | 2026 | コード | [コード](https://github.com/atecup/ATEC2026_Simulation_Challenge) |
| <a id="p-troncamp-2026-mani-solution"></a>**TRONCamp 2026 Mani Solution**：双腕 4 課題向けの ACT 解法、チェックポイントとデモデータを公開 | `TRON2`&nbsp;*sim* | [han-xudong](https://github.com/han-xudong) | 2026 | コード | [コード](https://github.com/han-xudong/troncamp-mani)&nbsp;·&nbsp;[モデル](https://huggingface.co/han-xudong/troncamp-mani-act)&nbsp;·&nbsp;[データセット](https://huggingface.co/datasets/han-xudong/troncamp-mani-dataset) |
| <a id="p-troncamp-2026-locomotion-solution"></a>**TRONCamp 2026 Locomotion Solution**：腕を固定したソールフット TRON2 の RL 歩行ポリシー、チェックポイントを公開 | `TRON2`&nbsp;*sim* | [han-xudong](https://github.com/han-xudong) | 2026 | コード | [コード](https://github.com/han-xudong/troncamp-locomotion)&nbsp;·&nbsp;[モデル](https://huggingface.co/han-xudong/troncamp-locomotion-rl) |
| <a id="p-openarm-mobile-manipulation-lab"></a>**OpenArm Mobile Manipulation Lab**：2 日間の MuJoCo・ROS 2 講座：OpenArm を二足または車輪台車に載せ、自然言語の指示で動かす（韓国語） | `TRON1`&nbsp;*sim* | [aha645](https://github.com/aha645) | 2026 | コード | [コード](https://github.com/aha645/openarms_llm_ex) |
| <a id="p-limx-tron1-learning"></a>**LimX Tron1 Learning**：Isaac Lab での学習を順を追って説明するインタラクティブガイド | `TRON1`&nbsp;*sim* | [jessiezhg](https://huggingface.co/jessiezhg) | 2026 | チュートリアル | [チュートリアル](https://huggingface.co/spaces/jessiezhg/LimX-Tron1-Learning) |
| <a id="p-zetin-robocup-2026"></a>**Zetin RoboCup 2026**：Isaac Lab でソールフット TRON1 のサッカーロボットに歩行・ボール追跡・シュートを学習（韓国語） | `TRON1`&nbsp;*sim* | [tae2yi](https://github.com/tae2yi) | 2026 | コード | [コード](https://github.com/tae2yi/Zetin_Robocup2026) |
| <a id="p-conducting-evaluation-with-oli"></a>**Conducting Evaluation System**：音楽教育向けの指揮動作の実演と評価システム、Oli のデジタルツインで実証 | `Oli`&nbsp;*sim* | 広東培正学院 | 2026 | 論文 | [論文](https://doi.org/10.1145/3806980.3807204) |
| <a id="p-every-embodied-troncamp-mani"></a>**Every Embodied: TRONCamp Mani**：Datawhale の具身 AI オープン講座、TRON2 双腕タスクを扱う TRONCamp Mani の章を収録（中国語） | `TRON2`&nbsp;*sim* | [Datawhale](https://github.com/datawhalechina) | 2026 | コード | [コード](https://github.com/datawhalechina/every-embodied/tree/main/15-Challenge%E7%AB%9E%E8%B5%9B/TRONCamp-Mani) |
| <a id="p-atec2026-logic-tars"></a>**ATEC 2026 Wheel-Legged Entry**：ATEC 2026 チャレンジ参加チームの強化学習訓練とシミュレーション配備 | `TRON1` `TRON2`&nbsp;*sim* | [Logic-TARS](https://github.com/Logic-TARS) | 2026 | コード | [コード](https://github.com/Logic-TARS/ATEC2026) |
| <a id="p-zetin-robocup-control"></a>**Zetin RoboCup Control**：RoboCup 2026 の試合用コード：TRON1 の下半身に自作の上半身とカメラを接続（韓国語） | `TRON1` | [newb-ops（ソウル市立大学 ZETIN）](https://github.com/newb-ops) | 2026 | コード | [コード](https://github.com/newb-ops/robocup-control-portfolio) |
| <a id="p-troncamp-mani-24zlha"></a>**TRONCamp Mani Solution 24ZlhA**：ACT とハードサンプルマイニング、マルチ GPU 学習、技術レポート付き。T4 のオンライン得点は 79/100 | `TRON2`&nbsp;*sim* | [upset666](https://github.com/upset666) | 2026 | コード | [コード](https://github.com/upset666/troncamp-mani-24ZlhA) |
| <a id="p-troncamp-mani-act-dp"></a>**TRONCamp Mani ACT + Diffusion Policy**：T1〜T3 は ACT、3 つのボウルを積む課題は Diffusion Policy、設計文書付き（中国語） | `TRON2`&nbsp;*sim* | [irvingskr](https://github.com/irvingskr) | 2026 | コード | [コード](https://github.com/irvingskr/troncamp-mani) |
| <a id="p-troncamp-mani-sormaker"></a>**TRONCamp Mani Solution SORMaker**：4 課題共通の ACT 学習・デプロイ手順、T3・T4 ポリシーの実行動画付き | `TRON2`&nbsp;*sim* | [SORMaker](https://github.com/SORMaker) | 2026 | コード | [コード](https://github.com/SORMaker/troncamp-mani) |
| <a id="p-hands-on-embodied-ai"></a>**Hands-on Embodied AI**：アルゴリズムから実機までのオープン講座、屋外 GNSS と Nav2 ナビゲーションを含む（中国語） | `TRON1` | [武漢大学 BRAIN Lab](https://github.com/Whu-BrainLab) | 2025 | コード | [コード](https://github.com/Whu-BrainLab/Embodied-AI-Tutorial)&nbsp;·&nbsp;[チュートリアル (zh)](https://mp.weixin.qq.com/s/YLKVi09hgImSuWUr_S6gJA) |
| <a id="p-canton-tower-robot-climbing-challenge"></a>**広州タワー ロボット登塔チャレンジ**：Oli が FastStair 手法で階段登りの優勝と最優秀精密制御賞を獲得 | `Oli` | LimX | 2025 | 論文 | [論文](https://arxiv.org/abs/2601.10365)&nbsp;·&nbsp;[結果 (zh)](https://www.sfccn.com/2026/1-1/5NMDE0NzNfMjA5MzM5NA.html) |
| <a id="p-rl-bipedal-locomotion"></a>**RL Bipedal Locomotion**：南方科技大学 ACR2025 授業課題：Isaac Lab での学習・再生・デプロイ | `TRON1`&nbsp;*sim* | [81578823 (SUSTech)](https://github.com/81578823) | 2025 | コード | [コード](https://github.com/81578823/RL_bipedal_locomotion_Isaaclab) |
| <a id="p-pointfootgym"></a>**pointfootGym**：南方科技大学 CLEAR Lab によるポイントフット学習テンプレート、Isaac Gym と legged_gym | `TRON1`&nbsp;*sim* | [Haokai Su (SUSTech CLEAR Lab)](https://github.com/SuDaxia-kai) | 2024 | コード | [コード](https://github.com/SuDaxia-kai/pointfootGym) |

## 産業応用

_17 件（2 グループ）_

LimX のロボットが関わる企業のオープンソースと公開された受賞を、出典リンクとともに収録しています。説明はリンク先の内容を要約したもので、商業上の関係についての LimX Dynamics の表明ではありません。掲載は LimX がその企業や製品を推奨することを意味しません。

### 企業のオープンソース

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-asimov-sim"></a>**Asimov Sim**：オープンソースのブラウザーシミュレーター、Oli・Luna と他 4 種の人形ロボットの歩行ポリシーを搭載 | `Oli` `Luna`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [ROBOT LTD](https://github.com/robot-ltd) | 2026 | コード | [プロジェクト](https://AsimovSim.com)&nbsp;·&nbsp;[コード](https://github.com/robot-ltd/asimov-sim) |
| <a id="p-versal"></a>**Versal**：ロボットの機種をまたいで使える操作モデル、実機 22 タスクをゼロショット評価 | `TRON2`&nbsp;<sub>複数機種</sub> | [LatentVerse](https://latentversetech.com) | 2026 | コード | [コード](https://github.com/LatentVerseTech/Versal)&nbsp;·&nbsp;[モデル](https://huggingface.co/LatentVerseTech/versal9b)&nbsp;·&nbsp;[レポート](https://latentversetech.com/assets/docs/versal_technical_report.pdf) |
| <a id="p-xense-openpi-for-tron2"></a>**Xense OpenPI**：双腕操作向けの Pi0.5 学習設定とリアルタイム推論 | `TRON2` | [Xense Robotics](https://github.com/XenseRobotics-AI) | 2026 | コード | [コード](https://github.com/XenseRobotics-AI/xense-openpi) |
| <a id="p-crest-tron2-description"></a>**TRON2 Description, Crest edition**：SFYG アームの手首カメラマウントに合わせて調整したロボットモデル | `TRON2` | [Crest Robotics](https://github.com/Crest-Robotics) | 2026 | コード | [コード](https://github.com/Crest-Robotics/tron2-robot-description) |
| <a id="p-artefacts-tron1-nav2-newton"></a>**TRON1 Nav2 in Newton**：Newton 物理シミュレータでの Nav2 経路追従テスト | `TRON1`&nbsp;*sim* | [Artefacts](https://github.com/art-e-fact) | 2026 | コード | [コード](https://github.com/art-e-fact/tron-navigation-demo) |
| <a id="p-xense-pico4-teleoperator"></a>**LeRobot Pico4 Teleoperator**：LeRobot 用の PICO 4 双腕遠隔操作プラグイン、TRON2 に対応 | `TRON2` | [Xense Robotics](https://github.com/XenseRobotics-AI) | 2026 | コード | [コード](https://github.com/XenseRobotics-AI/lerobot-teleoperator-pico4) |
| <a id="p-safesentinel-sonic-for-oli"></a>**SONIC Training for Oli**：31 自由度モデルで GEAR-SONIC 全身制御を学習、PICO VR 遠隔操作対応 | `Oli`&nbsp;*sim* | [SafeSentinel](https://github.com/safe-sentinel-co) | 2026 | コード | [コード](https://github.com/safe-sentinel-co/hu_d04_sonic_setup) |
| <a id="p-anima-ros2-sim-net"></a>**ANIMA ROS 2 Simulation Network**：TRON1 二足モデルを同梱した ROS 2 と Gazebo のシミュレーションスタック | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [RobotFlow Labs](https://github.com/RobotFlow-Labs) | 2026 | コード | [コード](https://github.com/RobotFlow-Labs/anima-ros2-sim-net) |
| <a id="p-artefacts-tron1-workspace"></a>**TRON1 Artefacts Workspace**：Artefacts ロボットテスト基盤を使った ROS 2 と Gazebo のデモ | `TRON1`&nbsp;*sim* | [Artefacts](https://github.com/art-e-fact) | 2026 | コード | [コード](https://github.com/art-e-fact/tron1-artefacts) |
| <a id="p-openmind-om1-sim"></a>**OM-sim**：ロボット OS「OM1」向け Isaac Sim 環境、ホイールフット TRON1・Go2・G1 に対応 | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [OpenMind](https://github.com/OpenMind) | 2026 | コード | [コード](https://github.com/OpenMind/OM-sim) |
| <a id="p-phanthy-motus-driver"></a>**Phanthy Motus Drivers**：4Paradigm の具身 AI 基盤 Phanthy Motus のハードウェアドライバ、TRON2 の双腕と車輪脚形態に対応 | `TRON2`&nbsp;<sub>複数機種</sub> | [4Paradigm](https://github.com/4paradigm) | 2026 | コード | [コード](https://github.com/4paradigm/phanthymotus-driver) |
| <a id="p-xense-tron2-pnp-dataset"></a>**Xense TRON2 Pick-and-Place Dataset**：触覚映像付きの遠隔操作 115 エピソード、Voxel51 が FiftyOne 形式でも公開 | `TRON2` | [Xense Robotics](https://huggingface.co/Xense) | 2026 | コード | [データセット](https://huggingface.co/datasets/Xense/tron2rt-pnp-0918)&nbsp;·&nbsp;[データセット (Voxel51)](https://huggingface.co/datasets/Voxel51/xense-tron2rt-pnp-115ep) |
| <a id="p-anima-ros2-bridge"></a>**ANIMA ROS 2 Bridge**：AI エージェントと ROS 2 ロボットをつなぐ DDS / WebSocket ブリッジ、LimX 機を自動識別し TRON1 モデルを同梱 | `TRON1`&nbsp;*sim*&nbsp;<sub>複数機種</sub> | [RobotFlow Labs](https://github.com/RobotFlow-Labs) | 2026 | コード | [コード](https://github.com/RobotFlow-Labs/anima-ros2-bridge) |
| <a id="p-cmriat-citadel"></a>**Citadel**：HDF5 の記録を LeRobot v2.1 に一括変換するロボットデータ管理ツール、例に TRON2 のデータを使用 | `TRON2`&nbsp;<sub>複数機種</sub> | [China Merchants Research Institute of Advanced Technology](https://github.com/cmriat) | 2026 | コード | [コード](https://github.com/cmriat/Citadel) |
| <a id="p-openmind-brainpack"></a>**OpenMind BrainPack**：TRON1、Unitree G1、Go2 に対応するモジュール式コンピュート・開発バックパック | `TRON1`&nbsp;<sub>複数機種</sub> | [OpenMind](https://github.com/OpenMind) | 2025 | コード | [コード](https://github.com/OpenMind/brainpack) |

### 受賞と評価

| プロジェクト | 機種 | 作者 / 組織 | 年 | 種別 | リンク |
|---|---|---|---|---|---|
| <a id="p-ieee-spectrum-robot-of-the-month-tron1"></a>**IEEE Spectrum Robot of the Month**：TRON1 が IEEE Spectrum 誌の「Robot of the Month」に掲載 | `TRON1` | IEEE Spectrum | 2026 | 報道 | [報道](https://doi.org/10.1109/MSPEC.2026.11595926) |
| <a id="p-rbr50-2025-tron1"></a>**RBR50 ロボティクス・イノベーション・アワード 2025**：TRON1 がマルチモーダル二足の研究開発プラットフォームとして選出 | `TRON1` | The Robot Report | 2025 | 報道 | [結果](https://www.therobotreport.com/rbr50-company-2025/tron-1-multi-modal-biped-offers-a-unique-rd-platform/) |

## 機種別

機種ごとに専用ページがあり、その機種を使った項目をすべてまとめています： [TRON1](robots/TRON1_ja.md) · [TRON2](robots/TRON2_ja.md) · [Oli](robots/Oli_ja.md) · [Luna](robots/Luna_ja.md)

機種ごと・カテゴリごとの掲載数：

| 機種 | 合計 | 移動 | 知覚 | マニピュレーション | エンボディドAI | ツール | 教育 | 産業 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [`TRON1`](robots/TRON1_ja.md) | **93** | 35 | 13 | 6 | 1 | 21 | 9 | 8 |
| [`TRON2`](robots/TRON2_ja.md) | **46** | 2 |  | 3 | 11 | 15 | 8 | 7 |
| [`Oli`](robots/Oli_ja.md) | **36** | 21 |  | 3 | 3 | 5 | 2 | 2 |
| [`Luna`](robots/Luna_ja.md) | **4** | 3 |  |  |  |  |  | 1 |

## コントリビュート

自薦も他薦も歓迎します。[Pull Request](https://github.com/limxdynamics/awesome-limx/edit/main/README.md)、[投稿フォーム](https://github.com/limxdynamics/awesome-limx/issues/new?template=add-project.yml)、またはメール [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com) でお送りください。英語・中国語・日本語・韓国語のどれでも構いません。収録基準は [CONTRIBUTING_ja.md](CONTRIBUTING_ja.md) をご覧ください。各カテゴリは年の新しい順に並んでいます。「種別」列は読者が得られるものを示します：すぐ動かせるもの（**コード**）、手順に沿って学べるもの（**チュートリアル**）、読むもの（**論文**）、メディア報道や発表（**報道**）。

掲載は LimX による推奨を意味するものではなく、権利はすべて原作者に帰属します。掲載の取り下げは、理由を問わずいつでも依頼できます。

提携・購入のお問い合わせは [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com) まで。


## このリストについて

LimX のロボットに関する公開情報を、各項目の出典リンクとともにまとめたものです。掲載は LimX Dynamics による推奨・認定・保証を意味せず、いかなる商業上の関係についての LimX の表明でもありません。第三者のプロジェクト、論文、名称、素材の権利はそれぞれの権利者に帰属し、各自のライセンスが適用されます。産業応用の項目は、リンク先の公開情報の内容を要約したものにすぎません。訂正や掲載の取り下げは [opensource@limxdynamics.com](mailto:opensource@limxdynamics.com) までご連絡ください。

## ライセンス

このリストは [CC0 1.0](LICENSE) で公開しています。リンク先のプロジェクトにはそれぞれのライセンスが適用されます。
