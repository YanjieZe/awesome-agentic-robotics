# Awesome Agentic Robotics

A reading list on how robots plan, act and improve through interaction. arXiv dates are first submissions. Project releases, workshop appearances and demos are dated separately. 🌟 marks verified open-source code.

## Trends in the collection

[Browse papers](#browse-by-method-and-task) · [GitHub star rankings by method and task](STAR-RANKINGS.md)

![Monthly publication counts and three-month trailing average. The current month is partial and excluded from the average.](assets/monthly.svg)

![All-time paper counts and shares by primary method, with monthly share trends](assets/method-share.svg)

![All-time counts and shares of task tags, with monthly share trends](assets/task-share.svg)

<details>
<summary>Compare recurring title terms across three periods</summary>

![Share of titles mentioning each term in three consecutive three-month periods](assets/title-terms.svg)

</details>

Each dated entry counts once by its primary link, including workshop papers and project releases. Backfilled papers appear in their original publication month. Monthly shares cover the last 12 complete months.

## Browse by method and task

S1 is the policy or skill that turns a goal into robot motion. Each paper appears once under its main demonstrated agent–S1 relationship. Task labels describe the downstream robot goal.

- [Agent Uses Robot](#agent-uses-robot) — The agent issues robot commands or generates the control program that executes them.
- [Agent Controls Policies](#agent-controls-policies) — The agent selects, sequences or supervises existing skills or policies. The executor translates each subgoal into motion.
- [Agent Trains Robot](#agent-trains-robot) — The agent builds or improves a separate robot policy or reusable skill through data collection, feedback, program revision or training.
- [Agent Learns to Be Robot](#agent-learns-to-be-robot) — The model that reasons about the task is trained to produce robot actions or executable action programs.

[Related evaluations and resources](#related-evaluations-and-resources) includes cross-method benchmarks, infrastructure and surveys.

**Task families** · Manipulation changes an object’s state. Locomotion & Navigation reaches a destination or executes a movement. Loco-Manipulation requires both moving the robot and handling an object. Interaction & Collaboration requires responding to a person or coordinating with another robot. Multiple labels indicate distinct evaluated goals.

## Agent Uses Robot

The agent issues robot commands or generates the control program that executes them.

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.51082), The Weight of Intelligence: How Many Experts Does a Robot Need?, [website](https://nvlabs.github.io/USDCraft/woi-rua), [GitHub](https://github.com/NVlabs/USDCraft), [code](https://github.com/NVlabs/USDCraft/tree/woi-rua)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.50728), LFO-BTG: A Symbolic Connection Approach for Decoupling Probabilistic VLM Planning and Execution via First-Principles Skills and Typed Behavior Trees, [GitHub](https://github.com/katsushi-ikeuchi/LFO-BTG)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50234), KalmanAgent: Prediction and Update for Autonomous Dynamic Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50100), DexTactile-Harness: Visuotactile In-Context Learning for Dexterous Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50021), StickRUA: From Mind to Humanoid Motion with Stick Figures, [website](https://stickrua.github.io), [GitHub](https://github.com/stickrua/stickrua.github.io)
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.49932), InsertHarness: Active Contact Sensing and Seating Verification for Peg-in-Hole Assembly with a Frozen Robot-Use Agent, [GitHub](https://github.com/AsakiSamaa/InsertHarness)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49828), Read, Act, Check: A Code-Writing Robot Agent with Task Knowledge from Human Demonstrations
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48582), RoboDB: Retrieval-Augmented Robot In-Context Learning from Internet Demonstrations, [website](https://wenqijiang.github.io/robot-rag/), [GitHub](https://github.com/WenqiJiang/robot-rag)
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47921), PreMo: Decoding Motion Trajectory from Frozen Vision Language Models for Robot Manipulation, [website](https://premo-motion.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46803), DuoRUA: Full-Duplex Human-Robot Interaction While Acting
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46256), RoSTA-0.1: Embodying an AI Agent in a Surgical Robot -- Needle Driving in Simulated Suturing Without Task Training, [GitHub](https://github.com/Rosota-Research/RoSTA-0.1)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.46283), Instant-RUA: Less Reasoning through Skill and Program Reuse, [website](https://chenkangjie1123.github.io/Instant-RUA), [GitHub](https://github.com/chenkangjie1123/Instant-RUA)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.47093), MixWorld: Sim-and-Real Co-Training for Robotic World Models
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45572), Agentic Interactive Real-to-Sim for Robotic Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44558), ActBridge Agent: Task-Agnostic Code-as-Action for Bimanual Manipulation, [GitHub](https://github.com/yaowu-ai/actbridge-robodojo-submission)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44968), VLMotion: Geometry-Grounded Foundation-Model Planning for Training-Free Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45018), Learning Which Experiences to Reuse in World Action Models, [GitHub](https://github.com/grounding-labs/warm-project)
  **Task · Manipulation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43096), Giving LLM Agents a Body: Zero-Shot Whole-Body Operation of Humanoid Robots
  **Task · Loco-Manipulation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43354), Feedback-Aware Task Grounding for Embodied Robots under Incomplete Human Guidance
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42507), Rank-JEPA: Relative Action Scoring with Latent Prediction Differences
  **Task · Manipulation**

- 🌟[arXiv 2026.12.26](https://arxiv.org/abs/2612.42946), CRANE: Training-Free Robot Manipulation with a VLM Agent, One Wrist Camera, and One Demonstration per Object, [GitHub](https://github.com/sunnyraj10411/CRANE)
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41839), TRIAD: A Tri-Layer Embodied Knowledge Graph for Precondition-Grounded Long-Horizon Planning
  **Task · Loco-Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41909), DexWAR: Reliable Dexterous Manipulation via World Model-Guided Action Refinement
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40565), MAC-Nav: Multi-Agent Collaborative Navigation via Text-Based Reasoning Trace Sharing
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41181), When Should Robot-Use Agents Forget?
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41192), One-shot contact-rich manipulation via keypoint-anchored retargeting
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41331), GroundedRUA: Local Physical Grounding for Long-Horizon Robot-Use Agents, [website](https://ingram78910.github.io/GroundedRUA/), [GitHub](https://github.com/Ingram78910/GroundedRUA)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41434), ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39633), The Geometry of Action-Induced Change in World Models, [GitHub](https://github.com/yupuyao/l2wm)
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38689), IC²: Imagine-Compare-Correct Planning with World Models for Aerial Image-Goal Navigation, [GitHub](https://github.com/honghongdev/ic2)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38731), Task and Motion Planning on Scene Graphs for Long-Horizon Object Rearrangement, IEEE Transactions on Robotics, [website](https://g-tamp.pages.dev/)
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38998), DCC-WM: Demasking Causal Construction for Image-Guided Action Planning in Medical Robotics
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39254), MV-JEPA: A World Model for Planning across Observation Conditions, [GitHub](https://github.com/Qingfeng-Liu/MV-JEPA)
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38306), WorldRUA: Zero-Shot Robot-Use Agents with a Built-in World Model, [website](https://wuro-ai.github.io/WorldRUA/), [GitHub](https://github.com/WURO-AI/WorldRUA)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38661), What Makes a Good Harness for Robot-Use Agents?, [website](https://henryliu0405.github.io/robo-pi/), [GitHub](https://github.com/henryliu0405/robo-pi)
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38771), Fast-CogNav: Efficient Cognitive Process Modeling for Object Goal Navigation with LLMs
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39037), Selection, Not Compression: Adaptive Context Management for Embodied Agents in Long-Horizon Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39195), OpenXNav: A Generalist Physical Agent for Any Open-World Navigation, [website](https://zyt-aim.github.io/OpenXNav)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39390), SPM-Nav: Persistent Space--Portal Memory for Zero-Shot Object Navigation, ICLR 2027
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37123), Linker-IRIS: Imagined References for Interaction Synthesis
  **Task · Manipulation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.37206), When World Models Stall: Execution-Conditioned Planning in Latent Space, [website](https://ecp-jepa.github.io/), [GitHub](https://github.com/Celveen/ECP-JEPA)
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37900), Spectral Latent World Models for Cadence-Flexible Planning, NeurIPS 2026 Workshop on Robot Learning with World Models
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.38041), Anytime Spatio-Semantic 3D Grounding for Online Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37427), Human-Inspired Perception Memory for Service Robots: Learning Places and Exit Views from a Single Guided Tour
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37020), Situating Memory for Embodied Navigation, ICLR 2027
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36158), LongRua-Mech: Agency Above, Accountability Below for Compositional Robot-Use Agents, [GitHub](https://github.com/LongShine-AI-Research/LongRua-Mech)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36391), ForceDuplex: Full-Duplex Force-Aware Robot Agents that Listen, Feel and Revise While Acting
  **Task · Manipulation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36513), TempoPlan: Programmatic Task Planning with Online Scene Adaptation for Laboratory Robotics, [GitHub](https://github.com/hbhuiyou/TempoPlan)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37187), Physical intelligence through interaction and unified belief-grounded reasoning
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37225), Agentic Robotic Ultrasound with an LLM Coding Agent
  **Task · Manipulation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.37232), StreamingRUA: Physical Choices Are All You Need for Streaming Robot-Use Agents, [GitHub](https://github.com/mikamikasuki/StreamingRUA)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37685), Frontier Models are Strong Closed-Loop Drivers
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35901), Seeing Beyond the Target: Guiding Multimodal Lifelong Navigation with Visual Context
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35234), Keep Moving, Robot, [website](https://suhzhang.github.io/AsyncRUA/)
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35894), Pace Your Tokens: Efficient Embodied Search in Open-world Indoor Scenes, [website](https://theialab.github.io/pace_your_tokens)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.33875), EmbodiMind: Advancing Physical Intelligence with Dense Learning through Bidirectional Self-Improvement
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34244), A Recursive Self-Improving Harness for Training-Free Generalist Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35138), A Cross-Embodiment Agent for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34237), Embodied Interaction Harness: A Real-Time Runtime for Multimodal Human-Robot Interaction
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.32891), InfiniRUA: Asynchronous Context Compaction for Continuous Robot Use
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.32974), Free-RUA: Training-Free Robotic Manipulation via Action-Conditioned 3D Grounding
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.33665), Embodied Hygiene Inspection: Zero-Shot Mobile Swabbing in Poultry Processing Facilities with Vision-Language Foundation Models
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30655), AeroDive: Skydive as a Zero-Shot Pilot for Aerial Vision-Language Navigation, [GitHub](https://github.com/Admire-ljb/AeroDive)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.31692), FLaME: Grounding Large Language Models for Embodied Reasoning of Spatial Processes, AAAI 2027, [GitHub](https://github.com/herolab-uga/FLAME)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.31068), From Episodic to Continual Robot-Use Agents for Long-Horizon Mobile Manipulation
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30130), DexSkydive: Real-Time Computer-Use Agents Steer In-Hand Manipulation through a Curve Dynamics Model, [website](https://gulucaptain.github.io/DexSkydive/), [GitHub](https://github.com/gulucaptain/DexSkydive)
  **Task · Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28275), SuperServo: How Can Precise System 0 Empower System 2 for Robotics?
  **Task · Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.27860), Lessons, Not Gradients: Experience-Driven Learning for Robotic Agents
  **Task · Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.29099), HERON-WorldRUA-Preview: Agentic Robots That Understand Their World Instead of Memorizing Tasks
  **Task · Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28172), CrossViewReasoner: Spatial Reasoning for Active Perception, [GitHub](https://github.com/ZhongyaoTuo/CrossViewReasoner)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.27959), Language-Guided Manipulation Planning with Implicit and Explicit Specifications
  **Task · Manipulation**

- 🌟[arXiv 2026.12.17](https://arxiv.org/abs/2612.28129), Stop Going Back and Forth: Closed-Loop Global Spatial Memory for Lifelong Object Navigation, [GitHub](https://github.com/StarHu215/LoopNav_code)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.27944), ATHENA: A Task-agnostic Harness for Embodied Navigation Agents
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.27440), Evaluating Foundation Models and Language Reasoning over Explicit and Implicit Command Understanding for Indoor Navigation
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.16](https://arxiv.org/abs/2612.26902), StreamRUA: Full-Duplex Streaming Robot-Use Agents, [GitHub](https://github.com/synsis/StreamRUA)
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26338), Fast Monitor, Slow Agent: Learning Phase-Aware Monitors for Robot Code Policies via Dynamically Stratified GRPO
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.23704), ReScope-H: Breakpoint-Driven Minimal-Disruption Plan Repair for Heterogeneous Multi-Robot Collaboration
  **Task · Interaction & Collaboration**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22483), Uni-MapX: Metric Point Clouds as Shared State for Robot-Use Agents, [GitHub](https://github.com/zhaolin-Sun-AI/Uni-MapX)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22655), FRAME: Fact-Grounded Reasoning and Arbitration for Multiple Embodied Agents on Edge Devices, [website](https://anonymous.4open.science/r/tdw-mat-04E5)
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22840), Reins: Agentic Autonomous Driving, [website](https://valeoai.github.io/Reins/), [GitHub](https://github.com/valeoai/Reins)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22771), LinkAgent 1.0: Bridging Continuous Human-Robot Interaction and Long-Horizon Embodied Task Execution
  **Task · Interaction & Collaboration + Loco-Manipulation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22791), Bayesian-RUA: Posterior-Guided Epistemic Control Across Robot-Use Agents, [GitHub](https://github.com/DataArcTech/Bayesian-RUA)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21312), Is Action Repair Enough for Embodied Planning? Joint Grounding-Action Repair from Plan Evidence, AAAI 2027
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.13](https://arxiv.org/abs/2612.20788), APXInf-RACE: An Efficient Robot-Use Agent System via Cloud-Edge Collaboration from Routing Policy Search to Execution, [GitHub](https://github.com/RLinf/APXinf-robo)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.13](https://arxiv.org/abs/2612.20497), Nav-RUA: A Robot-Use Agent for Generalized Navigation Tasks, [GitHub](https://github.com/leilegelei1/nav-rua)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.20083), Understanding Active Perception in MLLM-Based Robot Policies, [website](https://cownowan.github.io/mllm-active-perception/), [GitHub](https://github.com/CownowAn/mllm-active-perception)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.12](https://arxiv.org/abs/2612.20074), Self-Shot In-Context Learning for Robot-Use Agents, [website](https://ai-nuts.github.io/self-shot/), [GitHub](https://github.com/ai-nuts/self-shot-code)
  **Task · Manipulation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19615), SHAPE: Scaling Collaborative Planning in LLM-Powered Heterogeneous Multi-Robot Systems, CoRL 2026 Workshop on Learning Effective Abstractions for Planning (LEAP), [website](https://happyeureka.github.io/shape)
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18284), TERN: Training-Free, Interaction-Efficient Reasoning and Execution for Agentic Navigation, [website](https://genie-universal-algorithm.github.io/TERN/)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18237), SAFARI: Target-Adaptive Search over Functional Regions for Zero-Shot Object Navigation, AAAI 2027, [GitHub](https://github.com/Kaibooo/SAFARI)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18131), VENOM: A Persistent Embodied Agent with Continuous Presence, Multi-Horizon Tasks, and Evidence-Preserving Memory
  **Task · Interaction & Collaboration + Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.17877), ViewFly: Semantic Viewpoint Goal Planning for Zero-Shot Aerial Vision-and-Language Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.17848), ReCaP: Resumable Code as Policy with On-Demand LLM Recovery
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16436), ReasonGrasp: Grounded Vision-Language Reasoning for Constraint-Aware and Multi-Stage Task-Oriented Grasping
  **Task · Manipulation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.16642), LoopROS: A Deployable Embodied Recursive Self-Improvement Framework Based on Logical and Physical Constraints, [website](https://loopmaster.ai/loopros/?lang=en), [GitHub](https://github.com/Boxjod/LoopROS_Client)
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16165), Spatially-Grounded Lifelong Memory for Safe Task Planning of Embodied Agents
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17694), Active Scene Graphs in CORTEX: a probabilistic cognitive architecture designed around active inference
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17670), UruBots RoboCup@Home 2027 Team Description Paper, RoboCup@Home 2027 qualification
  **Task · Interaction & Collaboration + Loco-Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17077), L2M-RC: Calibration-Free Language-to-Motion Control under Hardware Variation via Residual Reinforcement Learning
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14929), SpecRUA: Speculative Robot-Use Agents, [GitHub](https://github.com/LAMDA-effML/SpecRUA)
  **Task · Manipulation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14496), PRUDENT-Nav: A Deliberative Harness for Reliable Lifelong Embodied Navigation, [GitHub](https://github.com/hbbOooO/PRUDENT-Nav)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14378), Dataset as Policy: Generalizing Dexterity through Agentic Composition, [website](https://jingliangli.com/DaP/), [GitHub](https://github.com/Lorenzo-0-0/DaP)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.09](https://arxiv.org/abs/2612.14377), MobileRUA: An Agent Framework for Household Mobile Manipulation, [website](https://kaname-madoka18.github.io/mobilerua-page/), [GitHub](https://github.com/kaname-madoka18/MobileRUA)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14322), When and What to Query in Robot Task Planning under Partial Observability
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13580), FlashRUA: Fast and Safe Robot-Use Agents via Action--Stop Decoupling
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13193), Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents, [website](https://robota-ai.github.io/robota-rsi/), [GitHub](https://github.com/robota-ai/robota-rsi)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.08](https://arxiv.org/abs/2612.12448), Kinex: One Self-Improving Agent for Every Robot, [website](https://kinex-agent.org/), [GitHub](https://github.com/stacx-lab/kinex)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.08](https://arxiv.org/abs/2612.13239), PhysGuide: Steering Robotic Actions through Active Physical Perception, [website](https://physguide.github.io/), [GitHub](https://github.com/Hahahehehehahahehehe/PhysGuide)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.11024), R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.11103), RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10533), ToaSt: Touch as a State for Agentic Robot Manipulation, [website](https://jaewony-agilab.github.io/ToaSt/)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10357), CARIO: Coding Agents for Long-Horizon Mobile Manipulation, [website](https://www.dstarai.com/cario/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10228), Game Agents Are Zero-Shot Robot Agents: Gamified Embodiment Alignment for Contact-Rich Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.05](https://arxiv.org/abs/2612.08579), Room-Mapping Robot: Comparing Frontier, RL and LLM Exploration, [GitHub](https://github.com/SodiumJu/room-mapping-robot)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.04919), Post-Grasp Retrieval in Cluttered Scenes via Zero-Shot VLM-guided Spatial Reasoning and Active Perception, [GitHub](https://github.com/HFTshoon/post-grasp-retrieval)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.05002), Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents, [GitHub](https://github.com/Harbara-Ai/ManipISA)
  **Task · Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05553), World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.02981), ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.01225), SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.01109), TouchMem: Improving Embodied Coding Agents with Tactile Memory
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40343), Frontier-as-Token: Structured Spatial Reasoning for Zero-shot Object Navigation, IROS 2026
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2612.02517), Towards Autonomous Mobile Testing with LLM-Guided Non-Invasive Interaction, SBES 2026
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41535), ScoutNav: Look-Act Decoupling for Cost-Efficient Agentic Vision-and-Language Navigation, [GitHub](https://github.com/BBYL9413/ScoutNav)
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40988), Coarse Intent, Fine Physics: Returning Latent Forecasts to a Planning Agent, [GitHub](https://github.com/HCPLab-SYSU/CIFP)
  **Task · Manipulation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39655), EmbodiedBrain: 3D Visual Harness for Embodied Agents
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39251), STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World
  **Task · Manipulation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39306), RecurNav: A Vision-Language Navigation Harness with Recursively Evolving Spatio-temporal Memory
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.28](https://arxiv.org/abs/2611.39028), O-STaR: Open-Vocabulary Object Search through Spatio-Temporal Reasoning on Furniture-Anchored Scene Graphs
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.11.28](https://arxiv.org/abs/2611.38702), Robo3D-VLM: Grounding Embodied Reasoning in 3D for Robotic Manipulation, [website](https://mingchaoqi.github.io/Robo3D-VLM/), [GitHub](https://github.com/MingchaoQi/Robo3D-VLM)
  **Task · Manipulation**

- [arXiv 2026.11.27](https://arxiv.org/abs/2611.36834), HoloNav-0: Specialist Foundation Models as Tools for Generalist Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36564), LEAP: Lean as Policy for Verifiable Robot Control
  **Task · Manipulation**
- 🌟[arXiv 2026.11.25](https://arxiv.org/abs/2611.34115), A Simple Yet Effective Agent for Open-World Aerial Object Search, [GitHub](https://github.com/beilu-zhuma/SimpleUAV)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33911), CoTAMP: Cooperative Task and Motion Planning for Quadruped Robots with Large Language Models, [website](https://woojin8098.github.io/CoTAMP/), [GitHub](https://github.com/Woojin8098/CoTAMP)
  **Task · Locomotion & Navigation + Interaction & Collaboration**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34485), SkySearcher: High-Altitude Onboard VLM Reasoning for Aerial Semantic Search
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.25](https://arxiv.org/abs/2611.34509), Long-Horizon Planning with Latent World Models via Graph Anchors, [GitHub](https://github.com/syed-nazmus-sakib/graph-anchors)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34915), Memory Is Not Ground Truth: Revising Navigation Authority under Unreliable VLM Evidence for Persistent Semantic Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34750), SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator, [website](https://serenos.github.io/solve-website)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32381), Does Research-Paper Context Improve LLM-Generated Quadruped Navigation? An Exploratory Simulation Study
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32986), CAPER: PartGround and PlanRefine for Reliable Manual-Guided Robotic Assembly Planning, [website](https://xhzzzz123.github.io/CAPER/)
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31205), ACAP: Asynchronous Coding Agents for Efficient Robot Control
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31201), Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness, [website](https://dravenalg.github.io/projects/Embo-Harness/)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.23](https://arxiv.org/abs/2611.30907), DexLatentWorld: 3D Cross-Embodiment Latent Action World Models for Zero-Shot Robotic Manipulation, [website](https://vinaymohan0409.github.io/DexLatentWorld/), [GitHub](https://github.com/VinayMohan0409/DexLatentWorld)
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30179), Trustworthy agentic lunar robotics: safety-constrained contingent planning with a foundation-model planner
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30666), Zhengrong: World Models with Pole-Based Action-Response Factorization for Direct Visual Planning
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.11.22](https://arxiv.org/abs/2612.11787), Governed Autonomous Nanoindentation on a Commercial Instrument with Large Language Model Agents, [GitHub](https://github.com/munireachnannory/llm-agents-nanoindentation)
  **Task · Manipulation**

- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29377), Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation, [GitHub](https://github.com/NTUMARS/ContactHarness)
  **Task · Manipulation**
- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29453), What Test-Time Training Corrects in Latent World Models? A Slow-Fast Approach
  **Task · Manipulation**
- [arXiv 2026.11.21](https://arxiv.org/abs/2611.28919), When Do Better Visual World Models Make Better Plans? Decision-Aligned Selection for Latent Planning
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.21](https://arxiv.org/abs/2611.28723), AERIN: Aerial Instance Navigation with a Visual World Model
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27639), SOAR: Training-Free Rank-Consistent Rollout Compression for Latent World Model Planning, [GitHub](https://github.com/starrywiki/SOAR)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27418), Beyond Future Views: Exploring Future-State World Models for Vision-Language Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27173), PACE-WM: Parallel World Modeling with Action History for Visual Planning, [GitHub](https://github.com/LHS180/PACE-WM)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.28350), Two Actions from One State: Fork Futures Teach JEPA World Models to Compare, [website](https://fork-jepa.github.io/)
  **Task · Manipulation + Locomotion & Navigation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.25415), Stuck in Place: Stall Diagnosis and Remedies for JEPA Planners, [GitHub](https://github.com/jhlee0619/unstick)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25679), LeCompass: Task-Level Execution through State-Indexed Interfaces, [GitHub](https://github.com/LeCompass/LeCompass.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25927), Fast-JEPA: Advancing the Success-Latency Frontier for Latent World Models, [GitHub](https://github.com/Sofilyzia/Fast-JEPA)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26503), JARVIS: An Agent That Designs, Builds, and Tests Circuit Boards on Its Own
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26706), Latent Space Planning with Sequential Monte Carlo
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24470), When to Refine: Selective Search for Frozen Visual World Models
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24375), SearchDiffusion: Information-Guided Diffusion Planning for Object Search
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24229), ProbeShare: Probing a Few, Sharing Across Many for Fast World-Model Planning
  **Task · Manipulation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.23620), How Uncertain Is My Action? Self-Correcting Visual Planning with Frozen World Models
  **Task · Manipulation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22132), DailyBrick: Language-Guided Synthesis of Brick Assembly Instructions, [website](https://spatialagentlab.github.io/DailyBrick.github.io/), [GitHub](https://github.com/SpatialAgentLab/DailyBrick.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.20593), JEPTERA: A Platform Agnostic JEPA-Assisted Model Predictive Planner for Urban UAV Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.21099), ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models, [website](https://showlab.github.io/ForceHarness), [GitHub](https://github.com/showlab/ForceHarness)
  **Task · Manipulation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19198), Self-Calibrating Vision-Agent-Action: Deploying Pick-and-Place to New Robot Cells without Demonstrations or Fine-Tuning
  **Task · Manipulation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18298), Objectives as Policies: Vision-Language Model Cost Programs for Contact-Rich Manipulation, [website](https://zihaolu001.github.io/oap-project/), [GitHub](https://github.com/ZihaoLu001/OaP)
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16632), Reins: Frontier Multimodal Models Driving Real Robot Arms on Long-Horizon Tasks, Zero-Shot, [GitHub](https://github.com/reins-robot/reins-robot.github.io)
  **Task · Manipulation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=78L8T5nsLM), Contact Code: A Typed Program Interface for Measurable and Repairable Contact-Rich Manipulation
  **Task · Manipulation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=sU18hA2zbD), Generalized Planning Interfaces for Agentic Robotics
  **Task · Manipulation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.16009), JustRUA: A Controlled Study of GPT-6 Robot-Use Agents, [GitHub](https://github.com/ZefanW/JustRUA)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12885), World In-Context Learning for Agentic Robot Manipulation, [GitHub](https://github.com/ArcheOne-AI/RoboScript)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12177), Embodied First Exam, [GitHub](https://github.com/mll-lab-nu/embodied-first-exam)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.11.06](https://arxiv.org/abs/2611.09847), Computer-Use Agents Are Embodied Generalists, [GitHub](https://github.com/Pranjal2041/cua-embodied)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.06](https://arxiv.org/abs/2611.09892), On Agentic Manipulation Policies, [GitHub](https://github.com/apple-aiml-research/ml-amp)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.11.05](https://arxiv.org/abs/2611.08209), RoboARCade: Benchmarking Agentic Robot Control
  **Evaluation**
- [arXiv 2026.11.04](https://arxiv.org/abs/2611.06184), Can Astra Solve RoboMME without Breaking the Bank?, [workshop](https://openreview.net/forum?id=F1qPCjfU0x), [GitHub](https://github.com/bingaochen/Astra-on-RoboMME)
  **Task · Manipulation**
- [arXiv 2026.11.04](https://arxiv.org/abs/2611.06863), Rethinking Self-Repair in Code-as-Policy Agents: What Drives Retry Success?
  **Task · Manipulation**
- [arXiv 2026.11.01](https://arxiv.org/abs/2611.01560), Democratizing Robot-Use Agents: A Unified Harness with Open Models, [GitHub](https://github.com/Open-RUA/uni-robot-agent)
  **Task · Manipulation**
- [arXiv 2026.10.31](https://arxiv.org/abs/2611.01112), Auriga Technical Report: A Task-Agnostic Agent Harness for Zero-Shot Embodied Manipulation, [GitHub](https://github.com/lose4578/Auriga)
  **Task · Manipulation**
- [arXiv 2026.10.22](https://arxiv.org/abs/2610.31841), FORCA: A Force-Aware Coding Agent for Contact-Rich Robot Manipulation, [GitHub](https://github.com/tanoom/forca)
  **Task · Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.30051), From Reasoning to Action: Benchmarking Frontier AI Models on LIBERO-10 Robot Manipulation Tasks, [GitHub](https://github.com/IRVLUTD/LLM_LIBERO)
  **Task · Manipulation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.27613), Embodied Task Agents Can Perform Fine Manipulation through Tactile In-Context Learning, [GitHub](https://github.com/No-518/Tactile-ETA)
  **Task · Manipulation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.27865), Frontier LLMs Enter the World of Robotics: A Cross-Model Evaluation on RoboColiseum
  **Task · Manipulation**
- [arXiv 2026.10.19](https://arxiv.org/abs/2610.27039), Embodied Playground: A Long-Horizon Agentic Robotics Benchmark for Physical, Strategic, and Spatial Reasoning, [GitHub](https://github.com/Winniechen2002/Embodied-Playground)
  **Task · Manipulation**
- [arXiv 2026.10.18](https://arxiv.org/abs/2610.25287), The Bitter Lesson Comes to Robotics
  **Task · Manipulation**
- 🌟[arXiv 2026.10.16](https://arxiv.org/abs/2610.23479), HexaShell: A Universal Harness for Robot Coding Agents in Simulation and the Real World, [website](https://hexafuture.ai/blog/hexashell-universal/), [code](https://github.com/HexaFuture/HexaShell)
  **Task · Manipulation**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.22496), Scaling Online Exploration for Robot Agents, [GitHub](https://github.com/robot-agent-exploration/rax)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.20560), PhySGA: A Physics-Space Grounded Agentic Framework for Generalizable and Interactive 3D Composition, [GitHub](https://github.com/AgenticEI/PhySGA)
  **Evaluation**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.20998), MoCaP: Mobile Code-as-Policies for Zero-Shot Mobile Manipulation from Passive Human Videos, [GitHub](https://github.com/MoCAP-7/MoCAP)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.18874), ChunkAct: Action Chunking for Agentic Robotics
  **Task · Manipulation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.17083), Declarative Reactive Robot Behaviors from Imperative Language Models
  **Evaluation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.17350), Can a Frontier VLM Serve as a Robot Policy for Memory-Dependent Manipulation?, [GitHub](https://github.com/jackbjed/embodied-astra-robomme)
  **Task · Manipulation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12457), SpatialHarness: Test-Time Spatial Scaffolding for Fine Robotic Manipulation, [GitHub](https://github.com/emilia113/SpatialHarness)
  **Task · Manipulation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12549), Fly-by-Code: Embodied Coding Agents for Aerial Manipulation with Active Visual and Physical Feedback, [GitHub](https://github.com/fly-by-code/fly-by-code.github.io)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10388), RoboQuest: Generalist Physical Agents that Search, Inspect and Test, [GitHub](https://github.com/declare-lab/RoboQuest)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.09588), Adaptive Code Generation for Controlling Robots
  **Evaluation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10409), RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments, [GitHub](https://github.com/robotworldai/robotworld)
  **Evaluation**
- [arXiv 2026.10.05](https://arxiv.org/abs/2610.06843), Recursive Video In-Context Learning for Agentic Robot, [GitHub](https://github.com/BWR-hhh/rvicl)
  **Task · Manipulation**
- [arXiv 2026.10.04](https://arxiv.org/abs/2610.04929), RobotUse: Allocating Computation, Context, and Decisions, [GitHub](https://github.com/robotuse-team/RobotUse)
  **Task · Manipulation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.01939), Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success but 65% Fewer Tokens, [workshop](https://openreview.net/forum?id=wKgMn9vqUi), [GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean)
  **Task · Manipulation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.02459), OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies, [GitHub](https://github.com/terminalworld/OpenRUA)
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.39507), LIBERO-Agent: Evaluating General-Purpose Agents for Direct Embodied Manipulation, [GitHub](https://github.com/dzj441/Libero-Agent)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.38078), MotorMind: Scaffolding General Vision Language Models for Zero-Shot Robot Manipulation, [GitHub](https://github.com/Motor-Mind/MotorMind-Code)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2610.14018), RoboHarness: A Simple Harness Outperforms VLA and World Action Models, [GitHub](https://github.com/BinceQu/RoboHarness)
  **Evaluation**
- [arXiv 2026.09.27](https://arxiv.org/abs/2609.33807), CodeActionBench: Evaluating Agentic Code-as-Policy for Embodied Manipulation, [GitHub](https://github.com/lyhkk/CodeActionBench)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29389), Robo-Harness K1: Harnessing Robot-Use Agents via Perception Augmentation, [GitHub](https://github.com/Robo-Harness/k1)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.30233), Coding Agents for Generalized Task and Motion Planning Problems, [GitHub](https://github.com/tomsilver/robocode)
  **Evaluation**
- [arXiv 2026.09.22](https://arxiv.org/abs/2609.28530), Know Your Body: A Harness for Direct and Self-Improving Robot Control with VLMs, [GitHub](https://github.com/Loule0-0/KnowBody)
  **Evaluation**
- [arXiv 2026.09.21](https://arxiv.org/abs/2609.24170), An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond, [GitHub](https://github.com/RoboProbe/RoboProbe)
  **Task · Manipulation**
- [arXiv 2026.09.19](https://arxiv.org/abs/2609.22925), "Dear LLaVA, Please Drive": A Depth-Aware Vision-Language Agent for Closed-Loop Robotic Control
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.19](https://arxiv.org/abs/2609.23133), AquaCap: A Training-Free Underwater Embodied Agent with Code-as-Policy
  **Task · Loco-Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20388), Navi-Agent: Unlocalized Monocular Navigation Agent
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20822), Coding Agents with Harness for Safe Robot Control
  **Task · Manipulation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.18435), WetRobo: A Reproducible Robot Kit for Coding Agents in Biological Laboratories, [GitHub](https://github.com/tsudalab/WetRobo)
  **Task · Manipulation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.19347), Kinematics-Grounded Agentic AI for Robotic Additive Manufacturing Process Planning
  **Evaluation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.19138), In-Context Robot Learning with VLM Agents, [GitHub](https://github.com/cheng-haha/GPT-Policy)
  **Evaluation**
- [arXiv 2026.09.11](https://arxiv.org/abs/2609.12541), Agent as Policy for Robotic Manipulation, [GitHub](https://github.com/agent-as-policy-2026/agent-as-policy)
  **Task · Manipulation**
- [arXiv 2026.09.09](https://arxiv.org/abs/2609.10522), Show-Harness: Just a VLM Agent Can Play Robots, [GitHub](https://github.com/showlab/Show-Harness)
  **Task · Manipulation**
- [arXiv 2026.09.01](https://arxiv.org/abs/2609.01404), Evaluating Multimodal LLMs as Generalist Vision-Language-Action Agents for Drone Control: Commanding, Approaching, Tracking and Searching, [GitHub](https://github.com/naver-ai/DroneCATS)
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.29](https://arxiv.org/abs/2608.29379), Bridging Semantics and Physics with Constrained LLMs for Safe and Trustworthy Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.08.21](https://arxiv.org/abs/2608.21031), PhysCaP: Grounding Code-as-Policy Agent with Physics-Informed Exploration, [workshop](https://openreview.net/forum?id=JprkI7JQDW), [GitHub](https://github.com/physcap/physcap)
  **Task · Manipulation**
- [arXiv 2026.08.19](https://arxiv.org/abs/2608.19281), APPROVE: Visual End-User-in-the-Loop Robot Programming with LLMs
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.08](https://arxiv.org/abs/2608.08183), Multi-modal Interactive Control of Robotic Arm based on Offline Large Language Models, [GitHub](https://github.com/2000222/Socratic-Models-ChatGLM)
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.03](https://arxiv.org/abs/2608.11246), Towards the Harness of Embodied Agents, [GitHub](https://github.com/EIT-HAI/Thea)
  **Evaluation**
- [arXiv 2026.08.01](https://arxiv.org/abs/2608.00775), ORCESTRA: VLM-driven Visual Robot programming in Mixed Reality
  **Evaluation**
- [arXiv 2026.07.28](https://arxiv.org/abs/2607.26148), Embodied Agents Take Control: Minimal-Interface Zero-Shot Agents Rival Industrial-Scale Policies in Vision-and-Language Navigation, [GitHub](https://github.com/jianzhou0420/MIP)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.13](https://arxiv.org/abs/2607.11119), VIA: Visual Interface Agent for Robot Control, [GitHub](https://github.com/hengyuan-hu/via)
  **Task · Manipulation**
- [arXiv 2026.06.30](https://arxiv.org/abs/2606.31158), LLM-Powered Interactive Robotic Action Synthesis from Multimodal Speech, Gestures, and Music
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.15](https://arxiv.org/abs/2606.16458), RHO: Your Coding Agent is Secretly a Roboticist, [GitHub](https://github.com/rho-robotics/rho-robotics.github.io)
  **Task · Manipulation**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.03047), ModuLoop : Low-Level Code Generation using Modular Synthesizer and Closed-Loop Debugger for Robotic Control
  **Task · Manipulation**
- [arXiv 2026.04.22](https://arxiv.org/abs/2604.20348), Bimanual Robot Manipulation via Multi-Agent In-Context Learning, [GitHub](https://github.com/alesspalma/icl_bimanual)
  **Task · Manipulation**
- [arXiv 2026.04.13](https://arxiv.org/abs/2604.10929), Ro-SLM: Onboard Small Language Models for Robot Task Planning and Operation Code Generation, [GitHub](https://github.com/ai-uavsec/Ro-SLM)
  **Evaluation**
- [arXiv 2026.03.27](https://arxiv.org/abs/2603.26997), ROSClaw: An OpenClaw ROS 2 Framework for Agentic Robot Control and Interaction
  **Evaluation**
- [arXiv 2026.03.23](https://arxiv.org/abs/2603.22435), CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation, [GitHub](https://github.com/capgym/cap-x)
  **Task · Manipulation**
- [arXiv 2026.03.16](https://arxiv.org/abs/2603.15134), Confusion-Aware In-Context-Learning for Vision-Language Models in Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.03.05](https://arxiv.org/abs/2603.05621), RACAS: Controlling Diverse Robots With a Single Agentic System, [GitHub](https://github.com/5FX4P/RACAS)
  **Evaluation**
- [arXiv 2026.02.24](https://arxiv.org/abs/2602.21161), ActionReasoning: Robot Action Reasoning in 3D Space with LLM for Robotic Brick Stacking
  **Task · Manipulation**
- [arXiv 2026.02.02](https://arxiv.org/abs/2602.02839), Language Movement Primitives: Grounding Language Models in Robot Motion
  **Task · Manipulation**
- [arXiv 2026.01.28](https://arxiv.org/abs/2601.20334), Demonstration-Free Robotic Control via LLM Agents, [GitHub](https://github.com/robiemusketeer/faea-sim)
  **Task · Manipulation**
- [arXiv 2026.01.27](https://arxiv.org/abs/2601.19510), ALRM: Agentic LLM for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2025.12.24](https://arxiv.org/abs/2512.21293), Quadrupped-Legged Robot Movement Plan Generation using Large Language Model
  **Task · Locomotion & Navigation**
- [arXiv 2025.12.09](https://arxiv.org/abs/2512.08629), See-Control: A Multimodal Agent Framework for Smartphone Interaction with a Robotic Arm
  **Task · Manipulation**
- [arXiv 2025.12.01](https://arxiv.org/abs/2512.02002), LLM-Driven Corrective Robot Operation Code Generation with Static Text-Based Simulation
  **Evaluation**
- [arXiv 2025.11.24](https://arxiv.org/abs/2511.19315), Rethinking Intermediate Representation for VLM-based Robot Manipulation
  **Task · Manipulation**

## Agent Controls Policies

The agent selects, sequences or supervises existing skills or policies. The executor translates each subgoal into motion.

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.51071), TANDEM: An MLLM-Guided Policy for Tactile-Informed Manipulation Beyond Demonstrations
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50648), TaskJev: Streaming Execution Monitoring for Hierarchical Robotic Agents
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50583), SnakeVLA: A Vision-Language-Action Model for Snake Robots, [GitHub](https://github.com/SnakeVLA/snakevla.github.io)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50263), ARMS: Alarm-triggered Routing with Matched Supervision for Frozen Vision-Language-Action Policies
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50262), ZYT-MoBoT-0.5: A Generalist Robot Mobility System
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50045), ConCap: Constraint- and Capability-Aware Brain-Cerebellum Collaboration for Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49995), MemoWrist: Spatial Memory for Real-Time Robot Manipulation with a Single Wrist Camera, [website](https://memowrist.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49986), Remember What Matters: On-Demand Memory for Long-Horizon Robotic Manipulation, [GitHub](https://github.com/quark404/OnCue)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49811), SCGNav: Spatial Cognition-Guided Object Goal Navigation with Vision-Language Models
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49599), DexFacet: Capability-Factored Learning for Long-Horizon Bimanual Dexterous Manipulation, [website](https://aus.bot/research/dexfacet)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49571), RecoverScope: Physical-State Scoped Skill Recovery for Robot-Use Agents, [GitHub](https://github.com/Jq-F/RecoverScope)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49521), Reasoning in Motion: A Hypothesis-Evidence-Decision Harness for LLM-Guided Recovery from Driving Disruptions, [website](https://xypeng12.github.io/reasoning-in-motion)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48877), Who Decides the Next Move? Phase-Aware Decision Allocation for Efficient Robot-Use Agents
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47935), Reflex-RUA: Fast and Cost-Effective Robot Use Agents via Co-Evolved Wrappers and Mixture-of-Policies
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47917), RoGeTA: A Hierarchical Real-to-Sim-to-Real Agentic AI Framework for General-Purpose Robotic Tasks
  **Task · Loco-Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47916), RASP: Recovery-Aware Scheduling and Planning for Mobile Manipulation under Task Insertion
  **Task · Loco-Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47997), RG-VLN: Benchmarking Underspecified Request Grounding in Vision-Language Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47561), SHSE: Short-Horizon Planning with Long-Horizon Guidance in Hierarchical World Models
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.45982), One Action Protocol for All Robots
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46665), DriveSys²: How General-Purpose Agents Share Control with Driving Models
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.46275), Deixis: Following Counterfactual Robot Instructions through Two Points, [website](https://jinzijie-bupt.github.io/Deixis), [GitHub](https://github.com/jinzijie-bupt/Deixis)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.46933), Neural Network Programming Across Architectures and Modalities, [GitHub](https://github.com/3800656636/neural-network-programming)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45040), AlphaBrain 2.0: A Brain-Inspired Embodied Foundation Model with Ultra-Long Memory and Safe Control
  **Task · Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44211), Versal: Generalizable, Language-Steerable Control Across Every Robot, [website](https://latentversetech.com/blog/versal.html), [GitHub](https://github.com/LatentVerseTech/Versal), [X · author: language-steered execution beneath an asynchronous planning agent](https://x.com/Gu__Zhang/status/2136192956147421515) (293 likes · 191,730 views · Dec 28, 2026)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44241), A Quadrupedal Guide Robot for Multi-Floor Indoor Navigation with Blind and Low-Vision Users, HRI 2027, [website](https://eth-pbl.github.io/quadruped-guide-robot), [GitHub](https://github.com/ETH-PBL/quadruped-guide-robot)
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44265), Gamma-Zero (γ₀): A Coarse-to-Fine World-Action Model for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44790), HERON-E0: Scaling Unified Skill Learning for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45130), S²Ctrl: Speculative Steering for Non-Blocking VLA Control, [website](https://chujie-wang.github.io/S2Ctrl), [GitHub](https://github.com/Chujie-Wang/S2Ctrl)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45387), Look Ahead Together, Act Locally: Learning a Shared Predictive Brain for Multi-Robot Manipulation, ICLR 2027, [website](https://look-ahead-together.github.io/), [GitHub](https://github.com/y-y-sheng/Look-Ahead-Together-Act-Locally)
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43326), What Must Be Learned to Adapt? Decision-Directed Identification Under Environment Shift
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43260), DexTacMimic: Toward Long-Horizon Dexterous Manipulation via Touch World Modeling, [website](https://hybdxxw.github.io/DexTacMimic), [GitHub](https://github.com/hybdxxw/DexTacMimic)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.27](https://arxiv.org/abs/2612.43755), RIVE: Can Image Editors Learn to Act Across Worlds?, [GitHub](https://github.com/S1inetzz/RIVE)
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42826), Dive2Sky: Onboard Closure for Agent-Operated Aerial Manipulation
  **Task · Loco-Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42533), ThinkBackVLA: Reason What Broke, Return to the Familiar for Retraining-Free Adaptation to Compound Mid-Task Changes
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42731), ReFlex: Real-Time Failure Monitoring and Pose-Adaptive Recovery Across Tasks
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42814), LazyRUA: Why Plan Again When You Can Act?
  **Task · Manipulation**

- 🌟[arXiv 2026.12.25](https://arxiv.org/abs/2612.41960), Don't Wait for the Brain: Latency-Aware Plan Prefetching and Re-grounding for Hierarchical VLA Agents, [GitHub](https://github.com/liuforge/dont-wait-for-the-brain)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.25](https://arxiv.org/abs/2612.42338), Code2World2Action: Code-Guided World Action Models, [GitHub](https://github.com/BWR-hhh/Coding-WAM)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40587), EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation, ICLR 2027, [website](https://ycsh15151.github.io/EquiKey-Page/), [GitHub](https://github.com/ycsh15151/EquiKey)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40608), Auriga-Atom: Hierarchical Composition of Deliberative Planners and Action Models for Bimanual Manipulation, [website](https://auriga.stelledge.com/atom/), [GitHub](https://github.com/StellarEdge-AI/Auriga-Atom)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41074), ForeGuard: Task-Grounded Predictive Multimodal Safety for Embodied Agents
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39582), Intuit-WAM: An Intuition-First World Action Model That Predicts Only What Its Memory Lacks
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38437), NUDGE: Efficient Structured Action Correction for Vision-Language-Action Models under Latency, [website](https://hongyoungjin.github.io/nudge_website/), [GitHub](https://github.com/Hongyoungjin/nudge_website)
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38688), Predicting What Matters: Calibrated Action Risk for Accepting Latent Forecasts in Dynamic Robot Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38641), Not Your Average Joe: Role-Guided Robot Acclimation at Deployment
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38929), RoboWeave: A Probabilistic Neural Skill Graph for Continual Decoupled Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39739), The Harness: One Agent Harness for Anything that Acts, [GitHub](https://github.com/EvolvingLMMs-Lab/the-harness)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36206), PlanSpan: Learning Adaptive Execution Horizons for Vision-Language-Action Models, [website](https://alek5k.github.io/plan_span/)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36514), HingeTrace: Learning Transferable 3D Motion Guidance for Articulated Object Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37544), Decouple to Plan, Recouple to Control: Long Horizon Goal Reaching using a World Model
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36163), HomeBody: A Humanoid That Explores, Remembers, and Acts on Its Own, [website](https://tml.stanford.edu/homebody/), [GitHub](https://github.com/Stanford-TML/homebody)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36600), BBM: Brain-Body Models for Real-Time Embodied Intelligence
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37035), TouchICL: Efficient and Evolving Tactile In-Context Learning for Contact-Rich Robot Manipulation, [website](https://jeffry-wen.github.io/TouchICL-Project-Page/), [GitHub](https://github.com/Jeffry-wen/TouchICL)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37610), Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent
  **Task · Interaction & Collaboration + Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35342), From AI/machine learning to governed action: a datadriven microservice-based architecture for cognitive agentic digital twins
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34800), FS-Nav: A Parallel Fast-Slow Dual-System Framework for Large-Model-Based Zero-Shot Object Navigation, Pattern Recognition
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35640), Reactive Control for Discrete Action Vision-Language Navigation: Bridging CoT-VLN Planners and Safe Execution, IRAI 2026
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.34840), OrbitVLN: Circular Spatial Reasoning for Panoramic Vision-and-Language Navigation, [website](https://allenxinn.github.io/OrbitVLN), [GitHub](https://github.com/Allenxinn/OrbitVLN)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34417), TreeHarness: Verified Task-Decomposed Search Trees for Experience Retrieval and a Causal Data Engine toward Recursive Self-Improvement
  **Task · Manipulation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.34811), LiveRUA: Towards Real-Time, Physically Interactive Robot-Use Agents, [GitHub](https://github.com/boss-server-ops/LiveRUA)
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34891), FoCo-WAM: Force-Enhanced Counterfactual World Action Models for LLM-Based Robot Agents
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35204), HoloAgent-1 Technical Report
  **Task · Manipulation + Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35449), DexWLA: Scaling Embodied Foundation Models for Agentic Dexterous Manipulation, [website](https://dexwla.github.io)
  **Task · Manipulation**

- [Project release 2026.12.18](https://nvlabs.github.io/SuperSONIC/SuperSONIC_v0.pdf), SuperSONIC: Scaling and Unifying Perceptive Skills for Humanoid Loco-manipulation, [website](https://nvlabs.github.io/SuperSONIC/), [X · author release and unified perceptive control](https://x.com/zhengyiluo/status/2133984763841241525) (1,300 likes · 200,378 views · Dec 20, 2026)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.30218), Etak: General Embodied Navigation with Evolving Associative Memory and Agentic Harness
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.30173), AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles
  **Task · Interaction & Collaboration**

- 🌟[arXiv 2026.12.17](https://arxiv.org/abs/2612.28726), RAC-Nav: Benchmarking and Improving Social Robot Navigation in Dynamic Human Environments, [website](https://rac-nav.github.io/), [GitHub](https://github.com/SII-ESILab/RAC-Nav)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26157), LLM²RBTP: Verified Multi-Robot Behavior Tree Planning and Runtime Adaptation
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26796), Integrating Large Language Models with Decentralized Robotic Control for Complex Manipulation in Healthcare Environments
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.27056), Safety Handshakes: Bidirectional Assurances for Hierarchical Embodied Systems
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26742), Can Astra Guide a VLA to Solve RoboMME? A Self-Evolving Harness for Memory-Dependent Manipulation, [website](https://legend717.github.io/astra-guide-vla-website/)
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.25795), RAMP: Risk-Aware Memory-Guided Planning for Embodied Agents
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24820), Smoke Before Fire: Sequential VLA Failure Detection for Timely Robot-Use Agent Intervention
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24836), Mind the Cache: Agentic KV Memory Control for World Action Models, [website](https://artificer-ai-lab.github.io/AMiND/)
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24612), CHIMERA: Compact Hybrid Intelligence for Precise Long-Horizon Robotic Assembly
  **Task · Manipulation**

- 🌟[arXiv 2026.12.15](https://arxiv.org/abs/2612.24607), Done or Gone Wrong, at a Glance: An Online Judge for Closed-Loop Embodied Agents, [website](https://glancer-project.github.io/), [GitHub](https://github.com/Jackie-Li-0228/Glancer)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.23458), Collaborative Autonomy under Limited Communication: Planning, Reasoning, and Multi-Agent Coordination
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22936), PRIORA: Integrating Multimodal Reasoning and Learned Action Priors for Generalist Robot Manipulation, [website](https://echo-nn.github.io/PRIORA/), [GitHub](https://github.com/EchO-NN/PRIORA)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22178), Emerge-Harness: Harnessing Skill-Specialized VLA for Robot Use Agent System
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22199), Emerge-ICL: A Unified Interaction Context for Robot Use Agent System
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22832), Playing to Their Strengths: Matching Task Objectives to Humanoid Motion-Tracker Capabilities, [website](https://matcha-humanoid.github.io/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22959), AtomHarness: Atomic-Level Harnessing for Efficient Agentic Robots
  **Task · Manipulation**

- [arXiv 2026.12.13](https://arxiv.org/abs/2612.20742), "Subtask Is All You Need" (and some more): A Subtask-Conditioned Control DiT for Robot Manipulation on VLABench
  **Task · Manipulation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19756), Future-Action-Aware Grasp Intent Reasoning for Multi-Step Service Robot Manipulation, ROBIO 2026
  **Task · Manipulation**

- 🌟[arXiv 2026.12.12](https://arxiv.org/abs/2612.19655), BENI Parkour: Depth-Based Obstacle Crossing for a Wheel-Legged Robot, [website](https://huggingface.co/spaces/XueruiWang/beni-parkour), [GitHub](https://github.com/Xuerui-Wang-oss/BENI_PARKOUR)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19520), ChassisHarness: Physics-Aware Safe Coordination of Autonomous Driving and Intelligent Chassis
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.19475), Bri4Dge: Bridging Agent Reasoning with World Model Prediction through 4D Point Steering, [website](https://lol-png.github.io/bri4dge/), [GitHub](https://github.com/LOL-png/bri4dge)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.11](https://arxiv.org/abs/2612.19034), PLAMI: Efficient Robot Agents for Long-Horizon Manipulation, [website](https://www.di.ens.fr/willow/research/plami/), [GitHub](https://github.com/sarapieri/plami)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.19032), Visual Thought Action Model: Grounding Video Foundation Models for Generalizable Robot Manipulation, [website](https://visual-thought-action-model.github.io/), [GitHub](https://github.com/visual-thought-action-model/visual-thought-action-model.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18668), Thinker-RSI: A Self-Improving Agentic Harness for Humanoid Robot, [GitHub](https://github.com/UBTECH-Robot/Thinker-RSI)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18174), ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.16773), CogScheduler: Agentic LLM-in-the-Loop Multi-UAV Scheduling for Critical Infrastructure Protection in Wildfires, IEEE T-ASE, [website](https://zhicongsun.github.io/cogscheduler), [GitHub](https://github.com/zhicongsun/CogScheduler)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16809), FleetClaw: An LLM-integrated coordination layer to increase operator situational awareness for heterogeneous robotic fleets with multimodal data sources
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16866), REVEAL: Agentic In-Hand Manipulation for Visual Exploration, [website](https://reveal-inhand.github.io/)
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16041), BodyHarness: An Efficient Path Toward General-Purpose Humanoid Autonomy
  **Task · Loco-Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16223), LabFixer: A Policy-Agnostic Execution Framework for Reliable Embodied Manipulation in Biomedical Laboratories, [GitHub](https://github.com/no-guess/LabFixer)
  **Task · Manipulation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14455), PhysSelf: Robots Recursively Refine Their Physical Self-Knowledge Through Self-World Reasoning
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.15907), Prompt2Fly: An LLM and Vision-Language Behavior Tree Framework for Autonomous Aerial Transportation, [GitHub](https://github.com/mrunaljsarvaiya/prompt2fly)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.15093), RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding, [website](https://robolive-latent2target.github.io), [GitHub](https://github.com/robolive-latent2target/RoboLive)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.09](https://arxiv.org/abs/2612.15277), Steer-S1: Scaling World-Action Models via Steerability Pretraining, [website](https://hanyangyu1021.github.io/Steer-S1), [GitHub](https://github.com/hanyangyu1021/Steer-S1)
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13192), GraphGit: A Robotic Manipulation System with Scene-Graph Memory and Checkable World Modeling
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.12919), PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13848), Agentic Progress Estimation for Robotic Tasks
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.12911), Embodied Veto for Vision-Language-Action Policies: Training-Free Runtime Subtask Selection via Low-Level Trajectory Previews
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.12812), Integrating Symbolic and World Model Planning via Learned Abstraction and Concretization
  **Task · Manipulation**

- 🌟[arXiv 2026.12.08](https://arxiv.org/abs/2612.13810), Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations, [GitHub](https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10984), NavRelay: Knowing When to Switch Skills in Compositional Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.06](https://arxiv.org/abs/2612.09397), CoDriveD2T: A Decision-to-Trajectory Grounding Framework for LLM-Based Cooperative Autonomous Driving
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.06](https://arxiv.org/abs/2612.09913), HumanWay: Human-Centric Social Reasoning and Trajectory-Guided Planning for Zero-Shot Vision-and-Language Navigation in Dynamic Multi-Human Environments
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.06](https://arxiv.org/abs/2612.09664), SParseToBody: Automated Loco-Manipulation Generation via Agentic Sparse Whole-Body Control, [website](https://chongyang-99.github.io/SparseToBody/)
  **Task · Loco-Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.05](https://arxiv.org/abs/2612.09158), SEER: State-Estimated Event-Triggered Replanning for Frozen Robot Foundation Models
  **Task · Manipulation**

- 🌟[arXiv 2026.12.05](https://arxiv.org/abs/2612.08956), LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation, [website](https://yangning-k.github.io/LoopVLN/), [GitHub](https://github.com/Yangning-k/LoopVLN_Code)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.06958), Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.06597), Context-Aware Failure Recovery for Long-Horizon Agentic Robot Task Execution
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05107), HandoffSelect: External Skill Retrieval and World-Model-Guided Selection for Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05148), CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning
  **Task · Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05833), ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors
  **Task · Loco-Manipulation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.02952), ReSOAR: Towards Responsive and Self-organizing Agentic Robot Systems
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.03276), EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.02](https://arxiv.org/abs/2612.03729), ActiveMoMa: Distilling Verified Active Recovery for Efficient Agentic Mobile Manipulation, [GitHub](https://github.com/Gamma-Robot/ActiveMoMa)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.02685), Aligning Arm-Guided Prosthetic Hands with Latent Human Intent through Uncertainty-Aware Semantic Reasoning
  **Task · Manipulation**

- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.04415), InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning, [website](https://InSync-robotics.github.io), [GitHub](https://github.com/InSync-robotics/InSync)
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.01123), DexIC: Dexterous Humanoid Agile Object Interaction Control and Skill Composition via World Models
  **Task · Loco-Manipulation**
- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.01281), HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation, [GitHub](https://github.com/YiFei632/HarnessNav-0)
  **Task · Locomotion & Navigation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.02446), WASD: Writing Agents Steer Dreams, [website](https://wasd-tasl.github.io/), [GitHub](https://github.com/WASD-TASL/WASD-TASL.github.io)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.40769), RoboVerify: A Self-Verification Framework for Agentic Robotics, [website](https://roboverify.github.io/), [GitHub](https://github.com/yzliu84/RoboVerify)
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41507), RoboNoid: Scaling Humanoid Intelligence through Agentic Composition and Adaptation, [GitHub](https://github.com/BAAI-Agents/RoboNoid)
  **Task · Loco-Manipulation + Interaction & Collaboration**
- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41697), WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception
  **Task · Loco-Manipulation**
- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41634), SkilledVLA: Integrating Classical Skills into Vision-Language-Action Models, [website](https://rumilog.github.io/skilledvla/)
  **Task · Manipulation**
- [arXiv 2026.11.30](https://arxiv.org/abs/2612.00384), Physical Coding for Brownfield Laboratory Automation with Multi-Modal Agentic Mobile AI Robot
  **Task · Loco-Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40946), RA-RT: Robot Agents in Real Time via Learned Asynchronous Skill Scheduling, [website](https://beingbeyond.com/research/ra-rt/)
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41012), UNMAKE: Language-Agent Planning over Structured World States for Adaptive Dual-arm Robotic Disassembly
  **Task · Manipulation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39991), Language-Guided Hierarchical Locomotion for Small-Scale Bipedal Robots: From Reinforcement Learning to Voice-Controlled Maze Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39194), ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video, [Demo 2026.11.12](https://atlas-humanoid.github.io/), [award](https://agentic-robotics-workshop.github.io/#awards), [GitHub](https://github.com/atlas-humanoid/atlas-humanoid.github.io)
  **Task · Loco-Manipulation**

- [arXiv 2026.11.28](https://arxiv.org/abs/2611.38435), ReflexMem: Fast, Verified Memory for Agentic Vision-Language-Action Policies
  **Task · Manipulation**

- [arXiv 2026.11.28](https://arxiv.org/abs/2611.38400), Patronus: A Hybrid-Modular Neuro-Symbolic Architecture for Agentic Driving in Long-Tail Scenarios
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37673), Where Do You Mean? Relational Belief Communication for Functional Robot Cooperation
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37799), Beyond Decoupled Control: Rethinking Whole-Body Navigation for Humanoid Robots
  **Task · Manipulation + Locomotion & Navigation + Loco-Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37830), Metric-VLA: Closing the Loop Between 3D Object Pose and Action, [website](https://colin-de.github.io/Metric-VLA/)
  **Task · Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37941), COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields, [website](https://compass-field.github.io/)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.27](https://arxiv.org/abs/2611.37955), Grounded in Imagination: Belief-Guided Embodied Task Planning in Uncertain, Dynamic Environments, [website](https://belief-act.github.io/), [GitHub](https://github.com/andyhandsom6/BeliefAct)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.11.26](https://arxiv.org/abs/2611.35981), Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36101), MoMa-MO: LLM-Guided Mobile Manipulation Among Movable Obstacles with Attribute-Grounded Obstacle Memory
  **Task · Loco-Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34914), Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34778), Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.33398), Best-of-N Test-Time Steering Can Lead to Reward Hacking in Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32493), CoFiNav: VLM-Guided Coarse-to-Fine Semantic Navigation for Open-Ended Last-Mile UAV Delivery
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32813), Atomic Policy: Composing Atomic Manipulation Skills with Agentic Reasoning, [website](https://aaronzkd.github.io/atomic-policy/)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32245), VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32186), SkillHarness: Execution-Aware Coordination with Plug-and-Play Skills for Long-Horizon Traversal, [GitHub](https://github.com/YurunChen/SkillHarness)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32533), Next-Manip: On-Demand Agent-Policy Collaboration for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31173), EmboEagle: An Efficient Agentic Embodied Framework for Long-horizon Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31037), SurgeCount: A Protocol-Guided Composition Harness for Bimanual Surgical Sponge Counting
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30667), LLM-Guided Compositional Continual Learning for Robot Manipulation with Gated Low-Rank Experts
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30550), Body and Soul: Decoupling Robotic Brain and Policy with RoboHarness-Zero
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30310), Seeing Together, Acting Apart: Shared Environmental Understanding for Multi-Robot Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30254), Innata-0: A Native Embodied World System with Model-Agent Co-Design, [website](https://baai-eai.github.io/innata-0/)
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30188), Calibrating World Action Models: From Adaptive System 2 Takeover to Self-Evolution
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30111), RoboThink: Let the Agent Think, Let the Policy Act, [website](https://robo-think.github.io/)
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.29912), SuperNav-1.5: Structured Spatial Memory For Agentic Navigation Systems
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29749), CarlHOI: Counterfactual Predictive Imagination for Generalizable Multi-Humanoid Object Interaction under Constrained Environments, [website](https://carlhoi.github.io), [GitHub](https://github.com/carlhoi/carlhoi.github.io)
  **Task · Loco-Manipulation**

- [arXiv 2026.11.21](https://arxiv.org/abs/2611.28563), Selective ROM Weight Storage for Responsive LLM Control on Edge Robots
  **Task · Manipulation**

- 🌟[arXiv 2026.11.21](https://arxiv.org/abs/2611.28585), AsyncMixVLA: Runtime Asynchronous Robot Policy Switching for Adaptation to Dynamic Environments, [GitHub](https://github.com/yerincho04/AsyncMixVLA)
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27011), FoRe: A Force-Guided Framework for Autonomous Grasp Recovery in Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27939), What Must a Model Tell a Planner? Outcome Interfaces for Risk-Aware Planning After Robot Damage
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27804), Generalist Action Critic: Harnessing Frontier Models in Autonomous Driving
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27638), Seeing Is Not Steering: Where Verifiable Reasoning Can Enter an End-to-End Driving Planner
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27338), Latent Jacobian Steer: Eliciting Contact-Rich Out-of-Distribution Behaviors from Pretrained Humanoid Controllers, [website](https://latent-jacobian-steer.github.io/), [GitHub](https://github.com/latent-jacobian-steer/latent-jacobian-steer.github.io)
  **Task · Manipulation + Locomotion & Navigation + Loco-Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27255), AceVLN: Asynchronous Cloud Edge Deployment of VLNs via Latent Scheduling and Compensation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27222), Bel: Step-Level Policy Improvement of Visual Agents Without Training
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27182), Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.26996), PonderPounce-WM: When Does Predicting the Future Help Context-Dependent Robot Control?, [website](https://worv-ai.github.io/ponderpounce-wm/)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.25587), Cognitive-Horizon Action Chunking: Memory-Guided Adaptive Reasoning for Embodied Navigation, [GitHub](https://github.com/phare111/chac)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26090), Dynamic Human-Robot Role Allocation through Entropy-Based Monitoring and LLM Reasoning
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26341), Reasoning on Call: Efficient Agentic Robot Control for Long-Horizon Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26596), PGX: Physically Grounded Execution for Long-Horizon Humanoid Loco-Manipulation, [website](https://kl-research.github.io/pgx)
  **Task · Loco-Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26858), Staleness Deadlines for Motion Plans during Onboard Reasoning
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.26825), Skill-JEPA: Learning Planner-Aligned Action Spaces for World Models, [GitHub](https://github.com/tcouso/Skill-JEPA)
  **Task · Manipulation + Locomotion & Navigation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.26745), MomentMem: Memorizing Key Moments for Robot Manipulation, [website](https://pku-value-lab.github.io/MomentMem), [GitHub](https://github.com/PKU-VaLuE-Lab/MomentMem)
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.25005), Inhabitant: An Agent Framework for Long-Horizon Human-Scene Interaction with Spatial Control and Quantitative Feedback, [website](https://ryenhails.github.io/Inhabitant/)
  **Task · Loco-Manipulation**
- 🌟[arXiv 2026.11.18](https://arxiv.org/abs/2611.25215), Bridging vision-language reasoning and learned control for legged navigation in the wild, [website](https://roam-hiking.github.io), [GitHub](https://github.com/leggedrobotics/roam)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23930), A Hierarchical Onboard Vision-Language-Navigation Framework for Aerial Robots in Complex Environments, [website](https://wyz000.github.io/VLN-AR/)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23926), GTI: Grounding Task Intent Throughout Long-Horizon VLA Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23843), RePlan-VLA: Progress-Aware Replanning for Long-Horizon Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.25254), Plan your Self-Adaptation! Ontology-Mediated Task and Architecture Co-adaptation Planning for Robots
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.18](https://arxiv.org/abs/2611.25243), Verify2Act: Critic-Guided Latent World Models for Verifying Language-Conditioned Manipulation Plans, [website](https://verify2act.github.io/), [GitHub](https://github.com/chrisantuseze/verify2act)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.17](https://arxiv.org/abs/2611.22584), InteractVLA: Turning VLAs into Interactive Tools for Agentic Robotic Manipulation, [website](https://lingwupro.github.io/InteractVLA/), [GitHub](https://github.com/LingwuPro/InteractVLA)
  **Task · Manipulation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22321), Beyond Episodic Recall: Experience-to-Knowledge Evolution for Lifelong Embodied Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22275), Heave-Ho: Decentralized Long-Horizon Multi-Humanoid Collaboration, [website](https://heaveho-humanoid.github.io/), [GitHub](https://github.com/heaveho-humanoid/Heave-Ho)
  **Task · Loco-Manipulation + Interaction & Collaboration**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.21517), Lazy-MOSAIC: Accelerating Skill-Centric Manipulation Planning with Learned Skill-Effect World Models
  **Task · Manipulation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.20676), Learning and Verifying Progress: Closed-Loop Agentic Planning with Progress-Enhanced Execution for Long-Horizon Vision-Language Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.15](https://arxiv.org/abs/2611.20230), A Matrix with Steps: An Episodic and Procedural Memory Method for Tool-Using Agents and Robots
  **Evaluation**
- [arXiv 2026.11.15](https://arxiv.org/abs/2611.19952), CRAFT: A Robot-Agent Harness with Scope-Aware Adaptation, [GitHub](https://github.com/zp312/CRAFT)
  **Evaluation**
- [arXiv 2026.11.15](https://arxiv.org/abs/2611.19912), AgenticJevNav: Agentic Object Search and Navigation via Event-Driven Verification
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19324), MARS: Dynamic Routing of Reinforcement-Learned Atomic Skills for Multi-Stage Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19131), Wireless Edge-Assisted Adaptive Latent Reasoning for Vision-Language-Action Models in Physical AI
  **Task · Manipulation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.17730), ERA: Error-Resistant Autonomous Object Navigation with Predicted Depth
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18026), A Generalizable Approach to Safety-Aware Robotic Behavior Planning with an Explicit Constraint Space
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16487), HeMeR: Heterogeneous Memory Reconciliation for Embodied Agents via Structured KV Reuse
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16386), Remember What Changes the Odds: Critic-Gated Event Memory for Long-Horizon Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17598), X-Nav Technical Report: Real-World Long-Horizon Indoor-to-Outdoor Navigation on a Humanoid Robot
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.12](https://arxiv.org/abs/2611.16671), NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning, [code](https://github.com/Xincheng-Tan/NSDL)
  **Task · Interaction & Collaboration**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=BCdDYO0jo9), SUTO: Failure-Localized Reasoning for Robot Task Planning and Execution
  **Task · Manipulation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.15317), BiPOP: Partial-Order Planning for Long-Horizon Bimanual Robotic Manipulation, [GitHub](https://github.com/Kchu/BiPOP)
  **Task · Manipulation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.15651), Recover, Don't Just Continue: Learning from Feedback for Physical Failure Understanding and Correction, [GitHub](https://github.com/pm1255/embodied-corrector)
  **Task · Manipulation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.15589), EMS-Nav: Embodied Multi-Scale Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.15093), Decide Before You Move: Diffusion-Generated Search Reference for Zero-Shot Open-Vocabulary Object Navigation in Semi-Static Environments
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.14834), Learning Low-Latency Action Verification for Frozen Vision-Language-Action Models, [GitHub](https://github.com/Wen-HanHsieh/hdh_sim)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13251), Curie's Jarvis: Autonomous Robotic Chemistry Experiments from Printed Protocols
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12409), Bridging Task Planning and Execution for Language-Conditioned Bimanual Manipulation, Humanoids 2026, [website](https://advrhumanoids.github.io/bridging-planning-execution/)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13039), Robo-MLT: Dual-System Robotic Manipulation for Long-Horizon Medical Laboratory Tasks, [GitHub](https://github.com/RoboMLT/Robo-MLT)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12139), BioMARS 2.0: a robotic biologist for formulating and adapting biological experiments
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13161), Cognitive Multi-Agent Search and Rescue: Language-Grounded Hierarchical Reinforcement Learning for Collaborative Robotics
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.12983), CAFE: Closed-Loop Autonomous Task Formulation and Execution without Instance-Specific Instructions, [GitHub](https://github.com/submissionforpaper/CAFE-Closed-Loop-Autonomous-Task-Formulation-and-Execution-without-Instance-Specific-Instructions)
  **Evaluation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11665), HINT-VLM: Humanoid Interactive Navigation over Rough Terrain with Embodiment-Grounded Vision-Language Model
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.03](https://arxiv.org/abs/2611.05058), Do Agentic Policies Need to Look at Every Step? Geometric Abstraction for Reasoning and Action, [website](https://geometric-abstraction.github.io/), [workshop](https://openreview.net/forum?id=CQFstcjx1Z), [GitHub](https://github.com/Spectraorder/geometric-abstraction)
  **Task · Manipulation**
- [arXiv 2026.11.02](https://arxiv.org/abs/2611.03584), TAMPAgent: Agentic Belief-Space Planning for Mobile Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.11.02](https://arxiv.org/abs/2611.04080), FEIJOA: Task-Driven Grounding and Execution for Mobile Manipulation, [workshop](https://openreview.net/forum?id=Eq3xq6KZDC)
  **Task · Loco-Manipulation**
- [arXiv 2026.11.01](https://arxiv.org/abs/2611.01404), Serving Agentic Robot Fleets: Workload Characterization, KV-Cache Thrashing, and Admission Control
  **Evaluation**
- [CoRL 2026.11](https://openreview.net/forum?id=k9EjTLL8bA), RAMT-VLA: Reliability-Aware Memory Tracing for Historical Support Assessment in Vision-Language-Action Models
  **Task · Manipulation**
- [CoRL 2026.11](https://openreview.net/forum?id=nBwRDRUdMc), MessyNav: Zero-Shot Navigation via Manipulation in Messy Environments, [website](https://messynav.github.io), [GitHub](https://github.com/messynav/messynav.github.io)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.30](https://arxiv.org/abs/2610.42053), REA: A Routed Embodied Agent Runtime for Asynchronous Brain-Cerebellum Control, [GitHub](https://github.com/InfRec-Cardinal/REA)
  **Task · Manipulation**
- [arXiv 2026.10.29](https://arxiv.org/abs/2610.40248), LLM-guided Planar Loco-Manipulation for Quadruped Robots
  **Task · Loco-Manipulation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35687), TrySee: Modular Perception-Enhanced VLM Grounding for Closed-Loop Robot Task Planning in Specialized Domains
  **Task · Manipulation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35686), FISRF: Flexible Instructional Scaffolding Reflection Framework for Robotics Task Planning with Large Language Model, [GitHub](https://github.com/fisrfplanning/fisrfplanning.github.io)
  **Evaluation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35832), Profiling a Frontier Agent with EBench: From Direct Control to Harness with Policy, [GitHub](https://github.com/InternRobotics/EBench)
  **Task · Manipulation**
- [arXiv 2026.10.25](https://arxiv.org/abs/2610.34370), ThinkLocoManip: A Whole-Body Control Agentic Harness for Legged Loco-Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.10.22](https://arxiv.org/abs/2610.30587), Know When to Escalate: Critic-Guided Adaptive Execution for Cloud-Local Embodied Agents
  **Evaluation**
- [arXiv 2026.10.22](https://arxiv.org/abs/2610.31427), FastHarness: Experience-Driven Review Scheduling for Vision-Language-Action Policies, [GitHub](https://github.com/FastHarness/fast-harness)
  **Task · Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.30043), TARSphere: A Robot-Oriented Full-Stack Framework for Long-Horizon Embodied Agents in Evolving Physical and Social Environments, [GitHub](https://github.com/xuyicheng-zju/TARSphere)
  **Task · Locomotion & Navigation + Loco-Manipulation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.28109), FIT-MAC: A Closed-Loop Multi-Agent Framework for Robust Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.10.17](https://arxiv.org/abs/2610.24603), Refuse the Harm, Complete the Task via Graph-of-Rules Planning for LLM-Enabled Robots
  **Evaluation**
- [arXiv 2026.10.16](https://arxiv.org/abs/2610.24016), CLARO: Clutter Aware Robot Orchestrator for Open-Vocabulary Grasping using VLM Agents
  **Task · Manipulation**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.21453), CarryOn: A Dual-Loop Harness for Personalized and Reliable Robot Assistance, [GitHub](https://github.com/JIA-Lab-research/CarryOn)
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.21211), An Agentic Framework for Proactive Robots with Procedural Assistance Memory, [GitHub](https://github.com/DAVIAN-Robotics/PAM)
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.19600), Cracking Mobile Manipulation: From Failure Diagnosis to Agentic Robot System, [GitHub](https://github.com/PKU-VaLuE-Lab/Cracking-Mobile-Manipulation)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.19618), F2A-ObjectNav: An Adaptive Agentic Architecture for Object-Goal Navigation
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.10.13](https://arxiv.org/abs/2610.17927), GLST: Global-Local Spatio-Temporal Memory Decomposition Framework for Online Chained-Goal Navigation, [CoRL 2026](https://openreview.net/forum?id=xyFvvMLQRo), [code](https://github.com/Yousef-Liang/glst)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.18307), I2O2I-Nav: A Benchmark with a Modular Agent for Long-Horizon Indoor-to-Outdoor-to-Indoor Navigation, [GitHub](https://github.com/i2o2i-nav/i2o2i_nav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.17089), Interactive Navigation Beyond Reachability: Benchmark and Agentic Framework, [GitHub](https://github.com/ZGCA-HMI-Lab/MultINav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.16238), Embodied Skill Bench: Benchmarking How Well Agents with Embodied Skills Perform on Physical Tasks, [GitHub](https://github.com/HanZhi306/EmbodiedSkill-Bench)
  **Task · Manipulation**
- [arXiv 2026.10.11](https://arxiv.org/abs/2610.15766), SurgiCLAW: An Interpretable Atomic-Skill Agent for Precision Robotic Micromanipulation
  **Task · Manipulation**
- [arXiv 2026.10.10](https://arxiv.org/abs/2610.15224), Persistent LLM Orchestration of Heterogeneous Robot Teams via Partial Delegation to Multi-Agent Protocols
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.10](https://arxiv.org/abs/2610.15038), Training-Free Multi-Agent Cooperative Embodied Search from Uncertain Vision-Language Priors
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.09](https://arxiv.org/abs/2610.13862), BT-Agent: Deploying Onboard Robot Agents with Behavior Trees and Multi-Fidelity Evaluation, [GitHub](https://github.com/fabiohuebel/bt-agent)
  **Evaluation**
- [arXiv 2026.10.09](https://arxiv.org/abs/2610.14341), CoPlanVLM: Coordinated Path Planning for a Robot Team using Vision Language Models, [GitHub](https://github.com/AICPS/CoPlanVLM)
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.14106), Embodied Zero-Shot Task Planning via Hardware-Aware LLM-VLM Integration for Grounded Robotic Manipulation, [GitHub](https://github.com/Ltankersley15/SK-Zero-Shot-Research)
  **Task · Manipulation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12793), Gamma: Grounded Multi-Agent Memory with Mechanical Audit for Memory-Intensive Manipulation, [GitHub](https://github.com/1999Lyd/GAMMA)
  **Task · Manipulation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12126), SuperNav: An Agentic Navigation System for Any Task in Any Scene, [GitHub](https://github.com/zju3dv/SuperNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12761), Verifier-Mediated Multi-LLM Coordination for Multi-Robot Path Planning
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10812), Skill-SLM: Agent Skill-driven Small Language Models for Reliable Robot Operation
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10962), iAm.md: Robot Skill Self-Assessment through Agentic Introspection for Unknown Open-Vocabulary Domains
  **Task · Loco-Manipulation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.09358), COOL: Curiosity-Driven Object Ownership Learning for Personalized Robotic Assistance, [CoRL 2026](https://openreview.net/forum?id=v4QUDwGroQ), [GitHub](https://github.com/SamiraHuber/cool)
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10787), NavGPT-3: Harnessing Context in a Hierarchical Navigation Runtime, [GitHub](https://github.com/metacognitionai/NavGPT-3)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.06](https://arxiv.org/abs/2610.07649), OntoPlan: An Ontology-Grounded Scene Representation and Agentic Framework for Scalable Robot Task Planning, [GitHub](https://github.com/namhyeongwoo/OntoPlan)
  **Evaluation**
- [arXiv 2026.10.05](https://arxiv.org/abs/2610.05964), From Social Reasoning to Embodied Interaction: An Agentic Framework for Social Robots
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.05](https://arxiv.org/abs/2610.08862), CIRRA: Dual-Level Continual Instruction Reconciliation with Ongoing Execution for Embodied Robot Agents in Interactive Household Tasks
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.05](https://arxiv.org/abs/2610.07477), MRPilot: Supervising and Intervening LLM-Based Multi-Robot Teams through Mixed Reality
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.04](https://arxiv.org/abs/2610.04916), PreAct-Nav: Agentic Reasoning Before Action for Urban Navigation, [GitHub](https://github.com/JJingXie/preact-nav-website)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.01178), Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.39915), NavHarness: Adaptive Goals for Agentic Vision-Language Navigation, [GitHub](https://github.com/navharness/navharness.github.io)
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.36808), Spotter: Let the Embodied Model Lead, and the VLM Reflect for It, [GitHub](https://github.com/zqc3117/Spotter)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.37554), Risk-Aware Semantic Grounding for Trustworthy LLM-Based Robot Planning
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.36595), Simple Agentic Memory for Generalist Robot Policies, [GitHub](https://github.com/simplearm/SimpleARM)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.34823), AGRO-SUVIDE: Agentic Robotics for Surgical Viscoelastic Debridement, [GitHub](https://github.com/surgical-robotics/AGRO-SUVIDE)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.36151), KPI: A Promptable Kernel for Physical Interaction on Humanoids, [workshop](https://openreview.net/forum?id=F7Dp4022mM), [GitHub](https://github.com/kpi-robot/kpi-robot.github.io)
  **Task · Loco-Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.34270), Bayesian Active Learning for Intent Disambiguation in Interactive Robot Planning, [CoRL 2026](https://openreview.net/forum?id=El4EDBhqCG), [GitHub](https://github.com/romanlee6/bal)
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.35965), Systematic Multi-Agent Vision-and-Language Navigation: Formulation, Benchmark, and Method, [GitHub](https://github.com/xyz9911/MA-VLN)
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.25](https://arxiv.org/abs/2609.31112), DualManip: Agentic Dynamic Manipulation via Dual-Path Semantic Reasoning and Geometric Adaptation, [GitHub](https://github.com/lichengxi1/Dualmanip)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29091), From Passive Execution to Active Exploration: Agentic Embodied Manipulation in Realistic Environments
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29964), World Action Agent: Harnessing VLMs for Robot Manipulation via World Action Rehearsal, [GitHub](https://github.com/ZYH-Lightyear/world-action-agent)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29043), Design and Evaluation of LLM Chaining-Based Task Planning for General Purpose Service Robots
  **Evaluation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29212), ADM-Planner: LLM-Guided Long-Horizon Planning for Mobile Manipulators with Attention-Enhanced Dynamic Memory, [GitHub](https://github.com/xjp99v5/ADM-Planner)
  **Task · Loco-Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.28973), AquaMend: Minimal Re-probing and Conditional Rollback for Latent-Belief Failures in Embodied Agents
  **Evaluation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.27612), RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.27340), Spatial and Semantic Reasoning for LLM-Driven Robot Navigation via MCP
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.27526), NavProbe: Evidence-Grounded Reasoning with Active Memory Retrieval for Zero-Shot Navigation, [GitHub](https://github.com/liujy25/NavProbe)
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.27720), CoRelNav: Collaborative Relational Navigation for Multi-Robot Spatially Constrained Semantic Navigation
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.21](https://arxiv.org/abs/2609.24055), Toward Human-in-the-Loop Robot Failure Recovery: Bridging Communication Gaps in Human-Robot Collaboration
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.20](https://arxiv.org/abs/2609.23841), Structured World-State Reasoning for Agentic Robotic Search
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.20](https://arxiv.org/abs/2609.23944), Topology-Informed Visual Prompting for Hierarchical Vision-Language-Action Control, [workshop](https://openreview.net/forum?id=RkzWx9Sfcz)
  **Task · Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.19974), MaskHarness-WAM: Instance-Grounded Harnessing for Long-Horizon Robot Manipulation, [GitHub](https://github.com/MaskHarness-WAM/maskharness-wam.github.io)
  **Task · Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20791), StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation
  **Evaluation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20330), RoboFind: Multi-Agent Personalized Object Search for People Who Are Blind or Have Low Vision
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.18869), KINO: A Keyframe Interface for VLM Planning and Whole-Body Control in Humanoid Loco-Manipulation, [GitHub](https://github.com/SC0K/kino)
  **Task · Loco-Manipulation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.19315), GAVEL: Graph World Models for Verified and Efficient Long-Horizon LLM Task Planning
  **Evaluation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.19413), From Rollout to Reset: A Graph-Based Harness for Autonomous Long-Horizon Manipulation Evaluation, [GitHub](https://github.com/intuitive-robots/HALTER)
  **Task · Manipulation**
- [arXiv 2026.09.15](https://arxiv.org/abs/2609.17771), HINT-Plan: Human Intention-Aware Robot Task Planning in Context-Rich Environments using Vision Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.14](https://arxiv.org/abs/2609.16331), ManiSkillFormer: Demonstration-Free Compositional Manipulation via Geometric Contracts and Agentic Skill Graph
  **Task · Manipulation**
- [arXiv 2026.09.14](https://arxiv.org/abs/2609.15976), MessyMem: Learning-from-Doing Memory for Mobile Manipulation, [GitHub](https://github.com/messymem/messymem.github.io)
  **Task · Loco-Manipulation**
- [arXiv 2026.09.14](https://arxiv.org/abs/2609.15195), HarnessVLN: Unifying Training-Free Embodied Navigation through an Agent Harness, [GitHub](https://github.com/AgibotGeneral/harnessvln)
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.11](https://arxiv.org/abs/2609.13335), Bridging Thought and Action: Taming Long-Horizon Instability in Open-Source LLM Agents with a MetaTool-Enhanced ROS Framework
  **Evaluation**
- [arXiv 2026.09.10](https://arxiv.org/abs/2609.11225), Harness Robotic OS: A Unified Embodied-Agent Runtime for Closed-Loop Quadruped Inspection
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.10](https://arxiv.org/abs/2609.11308), 2AM: Grounding Agent-Side Memory as Guidance for Steerable Action Models in Long-Horizon Manipulation, [workshop](https://openreview.net/forum?id=y0qBMe2qH3), [GitHub](https://github.com/agent-mem-action-model/agent-mem-action-model.github.io)
  **Task · Manipulation**
- [arXiv 2026.09.09](https://arxiv.org/abs/2609.10895), ReactHuman: A Physics-Grounded Benchmark for Human-Like Reactive Decision-Making in Embodied Multimodal LLMs
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.08](https://arxiv.org/abs/2609.08402), Towards Embodied Air-Ground Cooperative Object Search: Benchmark, Dataset and Agentic Method
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.08](https://arxiv.org/abs/2609.08444), Safe Task Planning with Long-Term Graph Memory for Embodied Agents, [GitHub](https://github.com/lty759/SafeMem)
  **Evaluation**
- [arXiv 2026.09.07](https://arxiv.org/abs/2609.07288), How Long Until Your Robot Ignores You? A Safety Benchmark for LLM Orchestrators in Human-Humanoid Collaboration, [GitHub](https://github.com/ipa-alb/llm-orchestrator-humanoid-safety-bench)
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.06](https://arxiv.org/abs/2609.06508), VLA-Corrector: Stage-Aware Observable State Understanding for Prompt-Based Closed-Loop Recovery of Vision-Language-Action Policies
  **Task · Manipulation**
- [arXiv 2026.09.05](https://arxiv.org/abs/2609.05985), A Brain-inspired Hierarchical Framework for Zero-Shot Robot Task Reasoning and Execution
  **Task · Manipulation**
- [arXiv 2026.09.02](https://arxiv.org/abs/2609.02653), HINT: Human-Intent Inception for Long-Horizon Robot Manipulation, [GitHub](https://github.com/robot-hint/HINT)
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.09.01](https://arxiv.org/abs/2609.01281), EmbodiedSkills: World Action Model-augmented Cascaded Skills for Vision-Language-Action Agent, [GitHub](https://github.com/ZJU4EmbodiedAI/EmbodiedSkills)
  **Task · Manipulation**
- [arXiv 2026.08.31](https://arxiv.org/abs/2608.30396), Scaffolding Foundation Models into Physical-World Agents Pushes the Frontier of Long-Horizon Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.30](https://arxiv.org/abs/2608.29537), AGM: Achievement-Grounded Memory for Closed-Loop Agents with Frozen VLA Policies
  **Task · Manipulation**
- [arXiv 2026.08.28](https://arxiv.org/abs/2608.28300), MaCoPlanner: LLM-Assisted Manual-Compiled Task Planning with Proactive Safety Verification for Robotic Industrial Panel Operation, [GitHub](https://github.com/XinGP/MaCoPlanner)
  **Task · Manipulation**
- [arXiv 2026.08.27](https://arxiv.org/abs/2608.26788), Decoupling Planning and Control for Instructable Agents, [GitHub](https://github.com/zinengtang/instruct-to-act-code)
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.27](https://arxiv.org/abs/2608.27225), STEP: State-Aware Task Estimation and Planning with Multi-Modal LLMs for Human-Robot Collaboration
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.24](https://arxiv.org/abs/2608.22971), ParallelWorld: Test-Time Scaling for Agentic Embodied Reasoning, [GitHub](https://github.com/AgenticEI/ParallelWorld)
  **Task · Manipulation**
- [arXiv 2026.08.23](https://arxiv.org/abs/2608.22657), Physical Agentic AI: An Architecture for Orchestrating a Robot Crew with LLMs, [GitHub](https://github.com/Liuuuxy/physical-agentic-ai)
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.23](https://arxiv.org/abs/2608.22149), Meta-Ctrl: Guaranteed Plan Generation by Decoupling Syntactic and Semantic Constraints, [CoRL 2026](https://openreview.net/forum?id=qQs6JndxfZ), [website](https://metactrlg.github.io), [GitHub](https://github.com/yidouweng/meta-ctrl)
  **Task · Manipulation**
- [arXiv 2026.08.22](https://arxiv.org/abs/2608.22035), Ludi₀.₁: An Agentic System for Socially Intelligent Robots
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.20](https://arxiv.org/abs/2608.19661), World-Model-Grounded LLM Planning for AUV and ASV Navigation Near Offshore Wind Farms, [GitHub](https://github.com/alswarya/auv-mission-planner)
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.18](https://arxiv.org/abs/2608.17512), Embodied-Navigator: Point, Think, Memorize, and Align for Efficient Navigation, [GitHub](https://github.com/ZJU-OmniAI/Embodied-Omni)
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.18](https://arxiv.org/abs/2609.27816), Safe Multi-Robot Coordination via VLM-LLM Reasoning and Reachability Analysis
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.16794), Neurosymbolic Embodied Agents
  **Evaluation**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.16889), Don't Drop the BATON: Long-Horizon Robot Manipulation via Agentic Subtask Exploration and Transition-aware Memory
  **Task · Manipulation**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.17146), PDDL-ART: Autonomous Symbolic Abstraction From Demonstration For Long-Horizon Robotic Manipulation Using Vision-Language Models
  **Task · Manipulation**
- [arXiv 2026.08.15](https://arxiv.org/abs/2608.15175), LAPF: LLM-Agent-Based Path Finder Using the UAVScenes Dataset
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.11](https://arxiv.org/abs/2609.26157), Toward User-Mediated Self-Repair in Ubiquitous Robots Through Goal-Oriented Agentic AI
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.10](https://arxiv.org/abs/2608.09516), HarnessWAM: Bridging Prediction and Deliberation in World Action Models
  **Task · Manipulation**
- [arXiv 2026.08.10](https://arxiv.org/abs/2608.09410), Skills in Weights, Memory in Code: Hybrid Learning for Memory-Dependent Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.08.10](https://arxiv.org/abs/2608.09816), Hierarchical Fast-Slow ReAct Agent for Zero-Shot Object-Goal Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.10](https://arxiv.org/abs/2609.26084), Vision-Language Models as copilots for Autonomous UAV Navigation: Analysis of Latency and Reliability in Degraded Environments
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.10](https://arxiv.org/abs/2608.09857), Agentic Harnesses: LLM-Driven Verification Layers for Robot Autonomy
  **Evaluation**
- [arXiv 2026.08.08](https://arxiv.org/abs/2609.26155), Toward Self-Repairing Ubiquitous Robots Using Goal-Oriented Agentic AI in Human-Robot Interactions
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.05](https://arxiv.org/abs/2608.04309), Structured LLM Reasoning for Zero-Shot Human--Robot Coordination Under Hidden Goals
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.05](https://arxiv.org/abs/2608.04933), Mimir: A Neuro-Symbolic Memory System with Dynamic Grounding for Embodied Agents in Interactive Environments
  **Evaluation**
- [arXiv 2026.08.04](https://arxiv.org/abs/2608.03924), ETA: A New Agentic Paradigm for Embodied Tasks, [GitHub](https://github.com/OpenMOSS/OpenETA)
  **Task · Manipulation**
- [arXiv 2026.08.02](https://arxiv.org/abs/2608.01428), When Replanning Becomes the Bottleneck: Budgeted Replanning for Embodied Agents, [GitHub](https://github.com/NEBULIS-Lab/BRACE)
  **Evaluation**
- [arXiv 2026.07.31](https://arxiv.org/abs/2607.29600), HAM-VLN: Harnessing Hierarchical Agentic Memory for Zero-Shot Vision-and-Language Navigation, [GitHub](https://github.com/an1iu/HAM-VLN)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.30](https://arxiv.org/abs/2607.27599), World Action Planner: Generalizable Robot Decision-Making with Action-Conditioned World Models, [workshop](https://openreview.net/forum?id=rNHO9vQF9h), [GitHub](https://github.com/XiangchengZhang/world-action-planner)
  **Task · Manipulation**
- [arXiv 2026.07.30](https://arxiv.org/abs/2607.27881), RoboBRIDGE: A Modular Framework for Bridging Policies to Robust Real-World Robotic Agents
  **Task · Manipulation**
- [arXiv 2026.07.29](https://arxiv.org/abs/2607.27180), HumanCLAW: Can Vision-Language Models Act Through a Body?, [GitHub](https://github.com/Human-CLAW/HumanCLAW)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.29](https://arxiv.org/abs/2607.26991), RL²-VLA: Adaptive RL Latent Compositional Steering with Test-Time Scaling for Vision-Language-Action Models, [workshop](https://openreview.net/forum?id=DdoqCu21kt), [GitHub](https://github.com/marmotlab/RL2-VLA)
  **Task · Manipulation**
- [arXiv 2026.07.25](https://arxiv.org/abs/2607.23045), Stress-testing large language model agents in a robotic chemistry laboratory
  **Evaluation**
- [arXiv 2026.07.23](https://arxiv.org/abs/2607.21725), Addressing the Orchestration Gap in Generalist Robots via Physical Agency, [workshop version](https://openreview.net/forum?id=SlmaqmaqW0), [GitHub](https://github.com/lianegalanti/Pigey)
  **Task · Manipulation**
- [arXiv 2026.07.20](https://arxiv.org/abs/2607.18060), RoboHarness: Memory-Driven Orchestration of Heterogeneous Robot Policies for Long-Horizon Planning, [GitHub](https://github.com/markli1hoshipu/RoboHarness)
  **Task · Manipulation**
- [arXiv 2026.07.20](https://arxiv.org/abs/2607.18580), STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models, [workshop](https://openreview.net/forum?id=ys5jtBPagk)
  **Task · Manipulation**
- [arXiv 2026.07.19](https://arxiv.org/abs/2607.17213), Retriever: Composing the Perception-Reasoning-Action Loop for Long-Horizon Manipulation, [GitHub](https://github.com/openretriever/retriever)
  **Task · Manipulation**
- [arXiv 2026.07.18](https://arxiv.org/abs/2607.16636), PhyAgentOS: A Self-Evolving Operating System for Embodied Agents with Decoupled Cognitive Planning and Physical Execution, [GitHub](https://github.com/PhyAgentOS/PhyAgentOS-core)
  **Task · Manipulation**
- 🌟[arXiv 2026.07.18](https://arxiv.org/abs/2607.16956), G2-Nav: Grounded and Guarded Vision-Language Costmaps for Robot Social Navigation, [CoRL 2026](https://openreview.net/forum?id=1zWj66605w), [code](https://github.com/centiLinda/G2-Nav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.15](https://arxiv.org/abs/2607.13653), Exploratory, Communicative, and Deployable: Vision-Driven Embodied Agents for Open-World Mobile Manipulation, [GitHub](https://github.com/InternRobotics/REAL)
  **Task · Loco-Manipulation**
- [arXiv 2026.07.15](https://arxiv.org/abs/2607.14252), MEMORA: Embodied Action Memory from Egocentric Videos for Reasoning and Planning, [GitHub](https://github.com/yuzihaowashu/MEMORA)
  **Evaluation**
- [arXiv 2026.07.13](https://arxiv.org/abs/2607.12220), Contract-Grounded Behavior Tree Synthesis via Coding Agents
  **Evaluation**
- [arXiv 2026.07.13](https://arxiv.org/abs/2607.12050), EFLUX: Elastic Multi-Robot Formation Navigation and Adaptation with Agentic LLMs
  **Task · Interaction & Collaboration**
- [arXiv 2026.07.09](https://arxiv.org/abs/2607.08448), Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents, [workshop](https://openreview.net/forum?id=vTOrVYhBnp), [GitHub](https://github.com/RLinf/RPent)
  **Task · Manipulation**
- [arXiv 2026.07.08](https://arxiv.org/abs/2607.06990), A Closed-Loop Multi-Agent Framework for Robust Multi-Robot Manipulation
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.07.08](https://arxiv.org/abs/2607.07403), Multi-Agent Robotic Control with Onboard Vision-Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.07.07](https://arxiv.org/abs/2607.06724), EvoPlan: Evolutionary Neuro-Symbolic Robot Planning with Spatio-Temporal Guarantees, [CoRL 2026](https://openreview.net/forum?id=HeUmGQaw3M), [GitHub](https://github.com/Nbhavyasai/evoplan)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.07](https://arxiv.org/abs/2607.06256), Diagnosing Semantic Handoff Failures in Agent-Orchestrated Vision-Language-Action Skill Composition
  **Task · Manipulation**
- [arXiv 2026.07.06](https://arxiv.org/abs/2607.05377), Cortex: A Bidirectionally Aligned Embodied Agent Framework for Long-horizon Manipulation, [GitHub](https://github.com/InternRobotics/Cortex)
  **Task · Manipulation**
- [arXiv 2026.07.06](https://arxiv.org/abs/2607.05482), TypeGo: An OS Runtime for Embodied Agents
  **Evaluation**
- [arXiv 2026.07.05](https://arxiv.org/abs/2607.04162), ACE: Agentic Control for Embodied Manipulation via Zero-shot Workflow Reasoning
  **Task · Manipulation**
- [arXiv 2026.06.30](https://arxiv.org/abs/2606.31200), Agentic RAG-VLM: Affordance-Aware Retrieval-Augmented Generation with Self-Reflective Planning for Robotic Grasping, [GitHub](https://github.com/tito02eai/Agentic-RAG-VLM)
  **Task · Manipulation**
- [arXiv 2026.06.30](https://arxiv.org/abs/2606.31339), Verification-Gated Agentic Mission-State Governance for Intelligent Industrial Multi-Robot Systems
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.29](https://arxiv.org/abs/2606.29774), Analytic Concept-Centric Memory for Agentic Embodied Manipulation
  **Task · Manipulation**
- [arXiv 2026.06.29](https://arxiv.org/abs/2606.30696), ViTL: Temporal Logic-Guided Zero-Shot Natural Language Navigation via Vision-Language Models
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.27](https://arxiv.org/abs/2606.28813), Human2Any: Human-to-Robot Transfer via Constraint-Aware Compositional Planning, [CoRL 2026](https://openreview.net/forum?id=h1yqzSoZ49), [website](https://human2any.github.io/), [GitHub](https://github.com/human2any/human2any.github.io)
  **Task · Manipulation**
- [arXiv 2026.06.27](https://arxiv.org/abs/2606.28760), Vision-Language Models for Deployable Social Robot Navigation: Bridging Semantic Reasoning and Low-Level Control
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.25](https://arxiv.org/abs/2606.27251), Advancing Omnimodal Embodied Agents from Isolated Skills to Everyday Physical Autonomy, [GitHub](https://github.com/EmbodiedForge/RAS_interactivate_planner)
  **Task · Loco-Manipulation**
- [arXiv 2026.06.25](https://arxiv.org/abs/2606.26588), Inference-Time Robot Behavior Steering through Physically-Aware Reconfiguration of Task-Structure, [CoRL 2026](https://openreview.net/forum?id=NCeeEHy8d5), [GitHub](https://github.com/PyyWill/ReStruct)
  **Task · Manipulation**
- [arXiv 2026.06.25](https://arxiv.org/abs/2607.09716), RoboNav-Arm: Agentic AI-Driven Navigation and Obstacle Avoidance for Robotic Manipulator in Cluttered Environments
  **Task · Manipulation**
- [arXiv 2026.06.24](https://arxiv.org/abs/2606.26423), CoStream: Composing Simple Behaviors for Generalizable Complex Manipulation, [CoRL 2026](https://openreview.net/forum?id=WeNTfF2Rks), [website](https://costream-simple.github.io), [GitHub](https://github.com/costream-simple/costream)
  **Task · Manipulation**
- [arXiv 2026.06.24](https://arxiv.org/abs/2606.25404), HEART: Coordination of Heterogeneous Expert Agents for Physically Grounded Robotic Task Planning
  **Evaluation**
- [arXiv 2026.06.22](https://arxiv.org/abs/2606.23565), HoloAgent-0: A Unified Embodied Agent Framework with 3D Spatial Memory, [GitHub](https://github.com/HorizonRobotics/HoloAgent)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.17](https://arxiv.org/abs/2606.19340), ZeroDex: Zero-Shot Long-Horizon Dexterous Manipulation via Multi-View 3D-Grounded VLM Reasoning
  **Task · Manipulation**
- [arXiv 2026.06.12](https://arxiv.org/abs/2606.14882), DynaHMRC: Decentralized Heterogeneous Multi-Robot Collaboration for Dynamic Tasks with Large Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.11](https://arxiv.org/abs/2606.13049), Y-BotFrame: An Extensible Embodied Agent Framework for Quadruped Robot Assistants, [GitHub](https://github.com/XDEI-Group/Y-BotFrame)
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.11](https://arxiv.org/abs/2606.13878), AnyGoal: Vision-Language Guided Multi-Agent Exploration for Training-Free Lifelong Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.10](https://arxiv.org/abs/2606.12402), DIRECT: When and Where Should You Allocate Test-Time Compute in Embodied Planners?, [CoRL 2026](https://openreview.net/forum?id=r2uaBmvWgH), [GitHub](https://github.com/jadee-dao/direct)
  **Task · Manipulation**
- [arXiv 2026.06.10](https://arxiv.org/abs/2606.12299), Learning What to Say to Your VLA: Mostly Harmless Vision Language Action Model Steering, [CoRL 2026](https://openreview.net/forum?id=z47bcul4Zk)
  **Task · Manipulation**
- [arXiv 2026.06.09](https://arxiv.org/abs/2606.10577), AgenticNav: Zero-Shot Vision-and-Language Navigation as a Tool-Calling Harness, [GitHub](https://github.com/Eas1L/agenticnav-anonymous-site)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.09](https://arxiv.org/abs/2606.10267), What Matters in Orchestrating Robot Policies: A Systematic Study of Hierarchical VLA Agents
  **Task · Manipulation**
- [arXiv 2026.06.08](https://arxiv.org/abs/2606.09258), Back to the Familiar Future: Failure Recovery for VLA Policies via Pre-Imagined Milestone Selection, [CoRL 2026](https://openreview.net/forum?id=JQvRoFU5aS)
  **Task · Manipulation**
- [arXiv 2026.06.08](https://arxiv.org/abs/2606.08992), SpaceVLN: A Zero-Shot Vision-and-Language Navigation Agent with Online Spatial Cognitive Memory and Reasoning
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.07](https://arxiv.org/abs/2606.08458), Personalized and Robust Proactive Robot Assistance with Uncertainty-Guided LLM Reasoning, [GitHub](https://github.com/PaInt-Lab/GLOBE)
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.06](https://arxiv.org/abs/2606.08169), CLASP: Language-Driven Robot Skill Selection and Composition using Task-Parameterized Learning
  **Task · Manipulation**
- [arXiv 2026.06.06](https://arxiv.org/abs/2606.08214), Agentic Neuro-Symbolic Planning and Commissioning for Human-in-the-Loop Industrial Robotics with Digital Twins
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.05](https://arxiv.org/abs/2606.07723), VoLo: A Physical Orchestrator for Open-Vocabulary Long-Horizon Manipulation, [GitHub](https://github.com/NVlabs/VoLoAgent)
  **Task · Manipulation**
- [arXiv 2026.06.04](https://arxiv.org/abs/2606.06493), HANDOFF: Humanoid Agentic Task-Space Whole-Body Control via Distilled Complementary Teachers, [GitHub](https://github.com/lzyang2000/HANDOFF)
  **Task · Loco-Manipulation**
- [arXiv 2026.06.04](https://arxiv.org/abs/2606.06061), A Conversational Framework for Human-Robot Collaborative Manipulation with Distributed Generative AI models, [GitHub](https://github.com/cogrob-tuni/franka-llm)
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.04226), PerceptTwin: Semantic Scene Reconstruction for Iterative LLM Planning and Verification, [GitHub](https://github.com/Velythyl/PerceptTwin)
  **Evaluation**
- [arXiv 2026.05.31](https://arxiv.org/abs/2606.00990), OSCAR: Obstacle Survival Curves for Adaptive Robot Navigation, [CoRL 2026](https://openreview.net/forum?id=hr2FYFod4n)
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.28](https://arxiv.org/abs/2605.29378), Decentralized LLM-Driven Coordination of Acoustic Robots for Contactless Object Manipulation
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.05.26](https://arxiv.org/abs/2605.26637), Enabling Extensible Embodied Capabilities with Tools
  **Evaluation**
- [arXiv 2026.05.26](https://arxiv.org/abs/2606.00104), PEACE: A Planner-Executor Agent with Constraint Enforcement for UAVs, [GitHub](https://github.com/erdemuysalx/PEACE)
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.19](https://arxiv.org/abs/2605.19314), ContextFlow: Hierarchical Task-State Alignment for Long-Horizon Embodied Agents
  **Evaluation**
- [arXiv 2026.05.14](https://arxiv.org/abs/2605.14504), When Robots Do the Chores: A Benchmark and Agent for Long-Horizon Household Task Execution
  **Evaluation**
- [arXiv 2026.05.13](https://arxiv.org/abs/2605.12920), Embodied Multi-Agent Coordination by Aligning World Models Through Dialogue, [GitHub](https://github.com/uiuc-conversational-ai-lab/partnr-dial-wmd)
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.12](https://arxiv.org/abs/2605.11951), From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation, [GitHub](https://github.com/EDEM-AI/AgentChord)
  **Task · Manipulation**
- [arXiv 2026.05.10](https://arxiv.org/abs/2605.09344), PECMAN: Perception-enabled Collaborative Multi-Agent Navigation in Unknown Environments
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.08](https://arxiv.org/abs/2605.07594), MemCompiler: Compile, Don't Inject -- State-Conditioned Memory for Embodied Agents, [GitHub](https://github.com/air-embodied-brain/MemCompiler)
  **Evaluation**
- [arXiv 2026.05.02](https://arxiv.org/abs/2605.01461), LLM-Foraging: Large Language Models for Decentralized Swarm Robot Foraging
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.02](https://arxiv.org/abs/2605.01368), Assistance Without Interruption: A Benchmark and LLM-based Framework for Non-Intrusive Human-Robot Assistance
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.01](https://arxiv.org/abs/2605.00663), Affordance Agent Harness: Verification-Gated Skill Orchestration, [GitHub](https://github.com/tenplusgood/A-Harness)
  **Evaluation**
- [arXiv 2026.05.01](https://arxiv.org/abs/2605.00943), ARIS: Agentic and Relationship Intelligence System for Social Robots
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.29](https://arxiv.org/abs/2604.26569), LLM-Flax : Generalizable Robotic Task Planning via Neuro-Symbolic Approaches with Large Language Models
  **Task · Locomotion & Navigation**
- [arXiv 2026.04.28](https://arxiv.org/abs/2604.26988), Robot Planning and Situation Handling with Active Perception
  **Task · Loco-Manipulation**
- [arXiv 2026.04.23](https://arxiv.org/abs/2604.22014), DM³-Nav: Decentralized Multi-Agent Multimodal Multi-Object Semantic Navigation, [GitHub](https://github.com/Multi-Agent-Robotics-and-Autonomy-Lab/DM3_Nav)
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.20](https://arxiv.org/abs/2604.18271), EmbodiedLGR: Integrating Lightweight Graph Representation and Retrieval for Semantic-Spatial Memory in Robotic Agents
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.19](https://arxiv.org/abs/2604.17252), Seeing Isn't Believing: Mitigating Belief Inertia via Active Intervention in Embodied Agents, [GitHub](https://github.com/WangHanLinHenry/EVU)
  **Evaluation**
- [arXiv 2026.04.15](https://arxiv.org/abs/2604.13942), Goal2Skill: Long-Horizon Manipulation with Adaptive Planning and Reflection
  **Task · Manipulation**
- [arXiv 2026.04.14](https://arxiv.org/abs/2604.12872), OVAL: Open-Vocabulary Augmented Memory Model for Lifelong Object Goal Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.04.14](https://arxiv.org/abs/2604.12831), VULCAN: Vision-Language-Model Enhanced Multi-Agent Cooperative Navigation for Indoor Fire-Disaster Response
  **Task · Locomotion & Navigation**
- [arXiv 2026.04.13](https://arxiv.org/abs/2604.11975), M2HRI: An LLM-Driven Multimodal Multi-Agent Framework for Personalized Human-Robot Interaction, [GitHub](https://github.com/project-m2hri/m2hri)
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.11](https://arxiv.org/abs/2604.10096), ABot-Claw: A Foundation for Persistent, Cooperative, and Self-Evolving Robotic Agents, [GitHub](https://github.com/amap-cvlab/ABot-Claw)
  **Evaluation**
- [arXiv 2026.04.09](https://arxiv.org/abs/2604.07833), Harnessing Embodied Agents: Runtime Governance for Policy-Constrained Execution, [GitHub](https://github.com/s20sc/harnessing-embodied-agents)
  **Evaluation**
- [arXiv 2026.04.08](https://arxiv.org/abs/2604.07395), A Physical Agentic Loop for Language-Guided Grasping with Execution-State Monitoring, [GitHub](https://github.com/WenzeWWZ123/Agentic-Loop)
  **Task · Manipulation**
- [arXiv 2026.04.07](https://arxiv.org/abs/2604.05427), Pre-Execution Safety Gate & Task Safety Contracts for LLM-Controlled Robot Systems
  **Evaluation**
- [arXiv 2026.04.06](https://arxiv.org/abs/2604.04664), ROSClaw: A Hierarchical Semantic-Physical Framework for Heterogeneous Multi-Agent Collaboration, [GitHub](https://github.com/ros-claw/rosclaw)
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.02](https://arxiv.org/abs/2604.02318), Stop Wandering: Efficient Vision-Language Navigation via Metacognitive Reasoning
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.29](https://arxiv.org/abs/2603.27583), LLM-Enabled Low-Altitude UAV Natural Language Navigation via Signal Temporal Logic Specification Translation and Repair, [GitHub](https://github.com/ppppyq/UAVs_Meet_Neuro-Symbolic-AI)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.26](https://arxiv.org/abs/2603.25353), SafeGuard ASF: SR Agentic Humanoid Robot System for Autonomous Industrial Safety, [GitHub](https://github.com/thanhnguyencanh/SafeGuard-ASF)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.25](https://arxiv.org/abs/2603.23909), DUPLEX: Agentic Dual-System Planning via LLM-Driven Information Extraction
  **Evaluation**
- [arXiv 2026.03.23](https://arxiv.org/abs/2603.21723), Can a Robot Walk the Robotic Dog: Triple-Zero Collaborative Navigation for Heterogeneous Multi-Agent Systems, [GitHub](https://github.com/triple-zeropp/Triple-zero-robot-agent)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.20](https://arxiv.org/abs/2603.20164), The Robot's Inner Critic: Self-Refinement of Social Behaviors through VLM-based Replanning, [GitHub](https://github.com/LimJiyu99/crisp-robot-behavior)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.20](https://arxiv.org/abs/2603.20182), IndoorR2X: Indoor Robot-to-Everything Coordination with LLM-Driven Planning, [GitHub](https://github.com/fandulu/IndoorR2X_project_page)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.19](https://arxiv.org/abs/2603.18520), Robotic Agentic Platform for Intelligent Electric Vehicle Disassembly
  **Task · Manipulation**
- [arXiv 2026.03.18](https://arxiv.org/abs/2603.17670), AgentVLN: Towards Agentic Vision-and-Language Navigation, [GitHub](https://github.com/Allenxinn/AgentVLN)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.18](https://arxiv.org/abs/2603.18210), GoalVLM: VLM-driven Object Goal Navigation for Multi-Agent System
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.13](https://arxiv.org/abs/2603.12939), RoboStream: Weaving Spatio-Temporal Reasoning with Memory in Vision-Language Models for Robotics, [GitHub](https://github.com/yu2hi13/RoboStream)
  **Task · Manipulation**
- [arXiv 2026.03.12](https://arxiv.org/abs/2603.11461), CoViLLM: An Adaptive Human-Robot Collaborative Assembly Framework Using Large Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.12](https://arxiv.org/abs/2604.16331), BrainMem: Brain-Inspired Evolving Memory for Embodied Agent Task Planning, [GitHub](https://github.com/MA0004YU/BrainMem)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.03.11](https://arxiv.org/abs/2603.10675), Cybo-Waiter: A Physical Agentic Framework for Humanoid Whole-Body Locomotion-Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.03.11](https://arxiv.org/abs/2603.10682), OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation toward Safety and Efficiency, [GitHub](https://github.com/Robotics-STAR-Lab/OnFly)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.10](https://arxiv.org/abs/2603.11080), SELF-VLA: A Skill Enhanced Agentic Vision-Language-Action Framework for Contact-Rich Disassembly
  **Task · Manipulation**
- [arXiv 2026.03.10](https://arxiv.org/abs/2603.09163), SPAN-Nav: Generalized Spatial Awareness for Versatile Embodied Navigation, [CoRL 2026](https://openreview.net/forum?id=nYkpEYmvbg), [GitHub](https://github.com/PKU-EPIC/SPAN-Nav-Web)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.08817), HMR-1: Hierarchical Massage Robot with Vision-Language-Model for Embodied Healthcare, [GitHub](https://github.com/Xiaofeng-Han-Res/HMR-1)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.07892), RoboRouter: Training-Free Policy Routing for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.08572), MetaWorld-X: Hierarchical World Modeling via VLM-Orchestrated Experts for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.10052), OmniGuide: Universal Spatial Guidance Fields for Enhancing Generalist Robot Policies, [CoRL 2026](https://openreview.net/forum?id=PEWWDUL10X), [website](https://omniguide.github.io), [GitHub](https://github.com/daniilidis-group/OmniGuide)
  **Task · Manipulation**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.07997), CMMR-VLN: Vision-and-Language Navigation via Continual Multimodal Memory Retrieval
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.07](https://arxiv.org/abs/2603.20233), SwiftBot: A Decentralized Platform for LLM-Powered Federated Robotic Task Execution
  **Evaluation**
- [arXiv 2026.03.06](https://arxiv.org/abs/2603.06914), SysNav: Multi-Level Systematic Cooperation Enables Real-World, Cross-Embodiment Object Navigation, [GitHub](https://github.com/zwandering/SysNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.06](https://arxiv.org/abs/2603.06064), Agentic LLM Planning via Step-Wise PDDL Simulation: An Empirical Characterisation
  **Evaluation**
- [arXiv 2026.03.05](https://arxiv.org/abs/2603.05185), Critic in the Loop: A Tri-System VLA Framework for Robust Long-Horizon Manipulation
  **Task · Manipulation**
- [arXiv 2026.03.05](https://arxiv.org/abs/2603.04762), LLM-Guided Decentralized Exploration with Self-Organizing Robot Teams
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.04](https://arxiv.org/abs/2603.03640), MistyPilot: An Agentic Fast-Slow Thinking LLM Framework for Misty Social Robots, [later preprint](https://arxiv.org/abs/2608.15549)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.02669), IMR-LLM: Industrial Multi-Robot Task Planning and Program Generation using Large Language Models, [GitHub](https://github.com/XiangyuSu611/IMR-LLM-Code)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.02772), Self-Evolutionary Replanning for Failure-Aware Motion Planning
  **Evaluation**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.03024), MA-CoNav: A Master-Slave Multi-Agent Framework with Hierarchical Collaboration and Dual-Level Reflection for Long-Horizon Embodied VLN
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.03148), From Language to Action: Can LLM-Based Agents Be Used for Embodied Robot Cognition?, [GitHub](https://github.com/ShinasShaji/llm-robot-cognition)
  **Task · Loco-Manipulation**
- [arXiv 2026.03.01](https://arxiv.org/abs/2603.01113), From Dialogue to Execution: Mixture-of-Agents Assisted Interactive Planning for Behavior Tree-Based Long-Horizon Robot Execution
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.25](https://arxiv.org/abs/2602.21670), Hierarchical LLM-Based Multi-Agent Framework with Prompt Optimization for Multi-Robot Task Planning
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.24](https://arxiv.org/abs/2602.21198), Learning from Trials and Errors: Reflective Test-Time Planning for Embodied LLMs, [GitHub](https://github.com/Reflective-Test-Time-Planning/Reflective-Test-Time-Planning)
  **Evaluation**
- [arXiv 2026.02.23](https://arxiv.org/abs/2602.20119), NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning, [CoRL 2026](https://openreview.net/forum?id=5cXsYqAjNs), [website](https://nova-plan.github.io/), [GitHub](https://github.com/jiahui-fu/NovaPlan)
  **Task · Manipulation**
- [arXiv 2026.02.23](https://arxiv.org/abs/2602.20323), PhysMem: Scaling Test-Time Memory for Embodied Physical Reasoning, [GitHub](https://github.com/haoyangli16/PhysMem)
  **Task · Manipulation**
- [arXiv 2026.02.18](https://arxiv.org/abs/2602.16898), MALLVI: A Multi-Agent Framework for Integrated Generalized Robotics Manipulation, [GitHub](https://github.com/iman1234ahmadi/MALLVI)
  **Task · Manipulation**
- [arXiv 2026.02.17](https://arxiv.org/abs/2602.15400), One Agent to Guide Them All: Empowering MLLMs for Vision-and-Language Navigation via Explicit World Representation, [GitHub](https://github.com/zeruili22/GTA)
  **Task · Locomotion & Navigation**
- [arXiv 2026.02.16](https://arxiv.org/abs/2602.14551), Replanning Human-Robot Collaborative Tasks with Vision-Language Models via Semantic and Physical Dual-Correction
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.14](https://arxiv.org/abs/2602.13850), Humanoid Hanoi: Investigating Shared Whole-Body Control for Skill-Based Box Rearrangement, [CoRL 2026](https://openreview.net/forum?id=3Ex2nEGqHP), [website](https://osudrl.github.io/Humanoid_Hanoi/), [GitHub](https://github.com/osudrl/Humanoid_Hanoi)
  **Task · Loco-Manipulation**
- [arXiv 2026.02.13](https://arxiv.org/abs/2602.13086), UniManip: Open-World Robotic Manipulation via Agentic Operational Graphs
  **Task · Manipulation**
- [arXiv 2026.02.13](https://arxiv.org/abs/2602.13081), Agentic AI for Robot Control: Flexible but still Fragile
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.02.10](https://arxiv.org/abs/2602.09430), AtomBridge: Agentic VLA Inference Plugin for Long-Horizon Tasks in Scientific Experiments, [GitHub](https://github.com/DEFENSE-SEU/Sci-VLA)
  **Task · Manipulation**
- [arXiv 2026.02.10](https://arxiv.org/abs/2602.09472), LLM-Grounded Dynamic Task Planning with Hierarchical Temporal Logic for Human-Aware Multi-Robot Handover
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.09](https://arxiv.org/abs/2602.08421), Decentralized Intent-Based Multi-Robot Task Planner with LLM Oracles on Hyperledger Fabric, [GitHub](https://github.com/farhadcuber/task-decomp)
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.09](https://arxiv.org/abs/2602.09002), From Obstacles to Etiquette: Robot Social Navigation with VLM-Informed Path Selection, [GitHub](https://github.com/AdaCompNUS/path-select-social-nav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.02.05](https://arxiv.org/abs/2602.06038), CommCP: Efficient Multi-Agent Coordination via LLM-Based Communication with Conformal Prediction, [GitHub](https://github.com/tasl-lab/CommCP)
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.04](https://arxiv.org/abs/2602.04157), A Modern System Recipe for Situated Embodied Human-Robot Conversation with Real-Time Multimodal LLMs and Tool-Calling
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.04](https://arxiv.org/abs/2602.04419), Integrated Exploration and Sequential Manipulation on Scene Graph with LLM-based Situated Replanning, [GitHub](https://github.com/buaa-colalab/EPoG)
  **Task · Loco-Manipulation**
- [arXiv 2026.02.04](https://arxiv.org/abs/2602.04129), KGLAMP: Knowledge Graph-guided Language model for Adaptive Multi-robot Planning and Replanning
  **Task · Interaction & Collaboration**
- [arXiv 2026.02.03](https://arxiv.org/abs/2602.03973), VLS: Steering Pretrained Robot Policies via Vision-Language Models, [GitHub](https://github.com/Xingting-Li/vls)
  **Task · Manipulation**
- [arXiv 2026.02.02](https://arxiv.org/abs/2602.01662), PLanAR: Planning-Language-Grounded Agentic Reasoning for Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.01.28](https://arxiv.org/abs/2601.20831), MemCtrl: Using MLLMs as Active Memory Controllers on Embodied Agents
  **Evaluation**
- [arXiv 2026.01.28](https://arxiv.org/abs/2601.20577), MeCo: Enhancing LLM-Empowered Multi-Robot Collaboration via Similar Task Memoization, [GitHub](https://github.com/TomWang-NPU/MeCo)
  **Task · Interaction & Collaboration**
- [arXiv 2026.01.26](https://arxiv.org/abs/2601.18492), DV-VLN: Dual Verification for Reliable LLM-Based Vision-and-Language Navigation, [GitHub](https://github.com/PlumJun/DV-VLN)
  **Task · Locomotion & Navigation**
- [arXiv 2026.01.21](https://arxiv.org/abs/2601.14681), FARE: Fast-Slow Agentic Robotic Exploration
  **Task · Locomotion & Navigation**
- [arXiv 2026.01.20](https://arxiv.org/abs/2601.13685), Toward Agentic AI: Task-Oriented Communication for Hierarchical Planning of Long-Horizon Tasks
  **Evaluation**
- [arXiv 2026.01.20](https://arxiv.org/abs/2601.14091), Zero-shot adaptable task planning for autonomous construction robots: a comparative study of lightweight single and multi-AI agent systems
  **Evaluation**
- [arXiv 2026.01.20](https://arxiv.org/abs/2601.13801), HoverAI: An Embodied Aerial Agent for Natural Human-Drone Interaction
  **Task · Interaction & Collaboration**
- [arXiv 2026.01.16](https://arxiv.org/abs/2601.11063), EmboTeam: Asymmetric State Grounding for Heterogeneous Multi-Robot Collaboration
  **Task · Interaction & Collaboration**
- [arXiv 2026.01.10](https://arxiv.org/abs/2601.06652), Follow the Signs: Using Textual Cues and LLMs to Guide Efficient Robot Navigation, [GitHub](https://github.com/kyj3274/VLM_NAV)
  **Task · Locomotion & Navigation**
- [arXiv 2026.01.09](https://arxiv.org/abs/2603.21013), A Framework for Low-Latency, LLM-driven Multimodal Interaction on the Pepper Robot
  **Task · Interaction & Collaboration**
- [arXiv 2026.01.07](https://arxiv.org/abs/2601.03956), CoINS: Counterfactual Interactive Navigation via Skill-Aware VLM
  **Task · Locomotion & Navigation**
- [arXiv 2026.01.02](https://arxiv.org/abs/2601.00555), LLM-Based Agentic Exploration for Robot Navigation & Manipulation with Skill Orchestration
  **Task · Loco-Manipulation**
- [arXiv 2025.12.29](https://arxiv.org/abs/2602.06967), Leveraging Adaptive Group Negotiation for Heterogeneous Multi-Robot Collaboration with Large Language Models, [GitHub](https://github.com/song-siqi/CLiMRS)
  **Task · Interaction & Collaboration**
- [arXiv 2025.12.24](https://arxiv.org/abs/2512.21220), RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic
  **Evaluation**
- [arXiv 2025.12.22](https://arxiv.org/abs/2512.19453), MaP-AVR: A Meta-Action Planner for Agents Leveraging Vision Language Models and Retrieval-Augmented Generation
  **Evaluation**
- [arXiv 2025.12.17](https://arxiv.org/abs/2512.15840), Large Video Planner Enables Generalizable Robot Control, [CoRL 2026](https://openreview.net/forum?id=PniGejQAdF), [website](https://www.boyuan.space/large-video-planner/), [GitHub](https://github.com/buoyancy99/large-video-planner)
  **Task · Manipulation**
- [arXiv 2025.12.16](https://arxiv.org/abs/2512.13974), Autonomous Construction-Site Safety Inspection Using Mobile Robots: A Multilayer VLM-LLM Pipeline
  **Task · Locomotion & Navigation**
- [arXiv 2025.12.11](https://arxiv.org/abs/2512.10605), LEO-RobotAgent: A General-purpose Robotic Agent for Language-driven Embodied Operator, [GitHub](https://github.com/LegendLeoChen/LEO-RobotAgent)
  **Evaluation**
- [arXiv 2025.12.02](https://arxiv.org/abs/2512.02810), Phase-Adaptive LLM Framework with Multi-Stage Validation for Construction Robot Task Allocation: A Systematic Benchmark Against Traditional Optimization Algorithms
  **Task · Interaction & Collaboration**
- [arXiv 2025.11.30](https://arxiv.org/abs/2512.00797), Transforming Monolithic Foundation Models into Embodied Multi-Agent Architectures for Human-Robot Collaboration
  **Task · Interaction & Collaboration**
- [arXiv 2025.11.28](https://arxiv.org/abs/2511.23300), SafeHumanoid: VLM-RAG-driven Control of Upper Body Impedance for Humanoid Robot
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2025.11.27](https://arxiv.org/abs/2511.22354), LLM-Based Generalizable Hierarchical Task Planning and Execution for Heterogeneous Robot Teams with Event-Driven Replanning, [GitHub](https://github.com/DanielMcSheehy/comuros)
  **Task · Interaction & Collaboration**
- [arXiv 2025.11.26](https://arxiv.org/abs/2511.21510), Tool-RoCo: An Agent-as-Tool Self-organization Large Language Model Benchmark in Multi-robot Cooperation, [GitHub](https://github.com/ColaZhang22/Tool-Roco)
  **Task · Interaction & Collaboration**
- [arXiv 2025.11.24](https://arxiv.org/abs/2512.00069), Enhancing Cognitive Robotics with Commonsense through LLM-Generated Preconditions and Subgoals
  **Evaluation**
- [arXiv 2025.11.21](https://arxiv.org/abs/2511.17335), Robot Confirmation Generation and Action Planning Using Long-context Q-Former Integrated with Multimodal LLM
  **Task · Interaction & Collaboration**
- 🌟[arXiv 2025.11.17](https://arxiv.org/abs/2511.13207), PIGEON: VLM-Driven Object Navigation via Points of Interest Selection, [CoRL 2026](https://openreview.net/forum?id=A1Wg3RqdsR), [code](https://github.com/pechpo/pigeon)
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2025.11.02](https://arxiv.org/abs/2511.00917), MAESTRO: Orchestrating Robotics Modules with Coding Agents for Zero-Shot Generalist Robots, [CoRL 2026](https://openreview.net/forum?id=BxW31Dilgn), [website](https://maestro-robot.github.io/), [code](https://github.com/penn-pal-lab/maestro)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2025.09.19](https://arxiv.org/abs/2509.16176), Agentic Aerial Cinematography: From Dialogue Cues to Cinematic Trajectories, [workshop](https://openreview.net/forum?id=AVqVpgtKYF), [GitHub](https://github.com/acdc-drone/acdc-drone.github.io)
  **Task · Locomotion & Navigation**
- [arXiv 2025.08.02](https://arxiv.org/abs/2508.01415), RoboMemory: A Brain-inspired Multi-memory Agentic Framework for Interactive Environmental Learning in Physical Embodied Systems, [CoRL 2026](https://openreview.net/forum?id=Q4ehHMIPmb), [GitHub](https://github.com/SP4595/RoboMemory-Code)
  **Evaluation**

## Agent Trains Robot

The agent builds or improves a separate robot policy or reusable skill through data collection, feedback, program revision or training.

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.51192), DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models, [website](https://projects.thelabone.org/dreamone), [GitHub](https://github.com/jyzhang1208/DreamOne)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.50692), Old Ideas, New Authors: Agent-Tuned Grasp Programs Rival Learned Models, [website](https://rpm-lab-umn.github.io/graspprog), [GitHub](https://github.com/sri299792458/GraspProg)
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49914), Auto-Adapter: Physics-in-the-Loop Robot Driver Synthesis for Embodied LLM Agents, REALM Workshop at EMNLP 2026
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49850), What Can a Robot Teach Itself in Simulation Between Real-World Trials?
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.49133), Do We Need Agents at Test Time? Rethinking Agentic Vision-and-Language Navigation, [website](https://Liwei-Zhu.github.io/A2G), [GitHub](https://github.com/Liwei-Zhu/A2G)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48653), Applications and Extensions of Heuristic Learning: Joint Optimization and Incremental Module Replacement in Robotics and Computer Vision, [GitHub](https://github.com/giogio444/heuristic-learning)
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48218), What Heuristic Learning Leaves Behind, [GitHub](https://github.com/koriyoshi2041/heuristic-learning-experiments)
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48312), AVeG: Agentic Generation of Verifiable and Task-Aware Simulation Environments for Embodied AI
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48047), ActMirror: Agentic Real2Sim Reconstruction from Monocular Manipulation Videos, [website](https://bear-ty.github.io/ActMirror_page/), [GitHub](https://github.com/bear-ty/ActMirror)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48606), MEMI: Reverse-Engineering What Robots Should Remember, [website](https://memi-robot.github.io/), [GitHub](https://github.com/memi-robot/memi)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.45878), SchemaRUA: Bootstrapping and Re-Bootstrapping Motor Skills for Robot-Use Agents
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46069), V2W: Vision-Guided Precision Dexterous Manipulation via Weight-Space Programming
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46234), Recursive Sim-to-Real: Co-Evolving a Simulator and a Policy through Physical Self-Improvement
  **Task · Manipulation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.46251), Code-Guided Policy Learning, [website](https://yutong021.github.io/CGPL), [GitHub](https://github.com/yutong021/CGPL)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46774), Keep What You Know, Fix As You Go: Evolving Vision-Language-Action Models Beyond Demonstrations
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.46009), Failure-Driven Flywheel
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45610), Can Large Language Models Directly Construct Neural Robot Policies?
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44077), SimFoundry: Closed-Loop Simulation Generation with Embodied Program Validation
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45318), ABot-Sim 0: From Sim-Ready 3D Assets to Real-World Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45486), An Interactive Self-driving Laboratory for Robot Component Discovery: Fingertip Design as a Case Study
  **Task · Manipulation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43366), E5prit: Explore, Envision, Execute, Evaluate, and Evolve in 4D for Robot-Use Agents, [website](https://e5prit.github.io/), [GitHub](https://github.com/E5prit/e5prit.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43622), SAGE-PhyRUA: Physical Self-Improvement for Precision Manipulation and Force Control
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42925), Agentic Iterative Training of Driving Controllers on Imperfect Behaviors
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42928), TACER: Verified 3D Tabletop Scene Generation for Simulation and Interaction
  **Task · Manipulation**

- 🌟[arXiv 2026.12.26](https://arxiv.org/abs/2612.43061), RUA-RSI: Robot-Use Agents That Build Worlds to Recursively Improve Themselves, [website](https://RUA-RSI.github.io/), [GitHub](https://github.com/RUA-RSI/RUA-RSI)
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41737), WareVerse: From Seeing to Interacting via Digital Twin Refinement for Warehouse Humanoids
  **Task · Loco-Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.42242), EvoPMG-Nav: Recursive Self-Improvement for Navigation over Physical Memory Graphs
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41662), Uni-MemRSI: Recursive Self-Improvement through Generalizable Memory for Robot-Use Agents, [GitHub](https://github.com/upstream001/Uni-MemRSI-page)
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41881), Scaling Physical Intelligence through Verifiable Experience, [website](https://synthoid.cn/verifiable-experience-rsi)
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41945), ImiAgent: Geometry-Grounded Agentic Imitation for Robotic Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.25](https://arxiv.org/abs/2612.42300), DexHarness: Harness Learning for Dexterous Manipulation, [website](https://krafton.ai/blog/dexharness), [GitHub](https://github.com/krafton-ai/DexHarness), [X · author: learning shared tools and reusable skills from execution traces](https://x.com/mynsng_/status/2137537200434651538) (76 likes · 4,622 views · Dec 29, 2026)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41243), YanLing: Contact-Centric Humanoid Skill Learning from Language and Human Demonstrations, [website](https://forgeai-robotics.github.io/YanLing), [GitHub](https://github.com/ForgeAI-Robotics/YanLing)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40243), Open-Ended Capability Expansion for Robots with General-Purpose Agents
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40330), STARS*: Staged Agentic Robotic Disassembly System with a Self-Improving Frontier Model, [website](https://stars-disassembly.github.io/), [GitHub](https://github.com/STARS-Disassembly/stars-disassembly.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40549), LoopRUA: A Self-Improving Robot-Use Agent: the Winning Solution to PhyRC 2027 Phase 1, [website](https://jiaming.im/looprua/), [GitHub](https://github.com/jiaming-ai/looprua)
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40783), Obs2Act: Co-Evolving Reusable Tools and Task Experience from Structured Execution Feedback
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40964), MoRA-World: A World Robots Can Practice In, [website](https://morphi-ai.github.io/world-engine/), [GitHub](https://github.com/morphi-ai/MoRA-World)
  **Task · Manipulation + Loco-Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41035), WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models, [website](https://dsba-lab.github.io/WSP4VLA/), [GitHub](https://github.com/DSBA-Lab/WSP4VLA)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41132), COLD: Correcting Open-Loop Dexterous Trajectories from Reinforcement Learning with LLMs and Human Feedback
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41600), LyapEvolve: Recursive LLM Self-Improvement via Feedback Prompting for Lyapunov-Based Control Synthesis
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.43759), The Laboratory as a World Model: An Agentic Physical AI Platform for Science
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39150), Expertise-Aware Curriculum Planning over Skill Hierarchies under Uncertainty about the Learner
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.40615), NetScribe: Learning to Write Robot Policy Networks from Expert Networks, [website](https://primorlee.github.io/NetScribe/), [GitHub](https://github.com/primorLee/NetScribe)
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39999), What Should We Collect Next? Budget-Aware Data Mixture Allocation for Policy Hill Climbing
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38342), Code of Conduct: Code-Only Policies for Embodied Urban Navigation, [website](https://sii-esilab.github.io/coco), [GitHub](https://github.com/SII-ESILab/CoCo)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38679), Agent-Guided Reinforcement Learning for Robot Policy Improvement
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39353), Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate, [GitHub](https://github.com/biuboomc/Multivac-RSI)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36440), PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations, [website](https://anda-he.github.io/PIVOT-Web/), [GitHub](https://github.com/Anda-he/PIVOT-CodeBase)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36946), VSAP: Visual Servoing as Policies -- Agentic Design for Real-Time Manipulation, [website](https://vsap-robot.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37328), AgenDexGrasp: Universal Dexterous Grasping with Agent-Learned Skills, [GitHub](https://github.com/NUS-LinS-Lab/AgenDexGraspWeb)
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34776), AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving, [GitHub](https://github.com/NoctYang/AutoRSI)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.33811), Vision-Language Judges Prevent Reward Hacking in Robot Manipulation RL
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35965), Scaling by Structure: The Champion Solution to the 2026 BEHAVIOR Challenge, BEHAVIOR Challenge 2026 champion solution
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35592), Scaling Reinforcement Learning in World Models for Generalist Embodied Agents, [website](https://mbrl-scaling.org/)
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34830), PARIS: A Physical Agent-in-the-Loop Recursive Improvement System for High-Precision Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35514), Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots, [website](https://simon-agentic-humanoid.github.io/), [X · author: debugging physical failures and accumulating executable skills](https://x.com/RunpeiDong/status/2135362720912523702) (954 likes · 185,478 views · Dec 26, 2026)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35284), Autonomous Agentic Learning of Manipulation Skills from a Single Teleoperation Demonstration
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.33033), EndoNav-RSI: Decision-Level Attribution of Autonomy in Self-Improving Robotic Endoscopy
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.33100), ScenePress: Fast, Low-Cost, Simulation-Ready Indoor Worlds from Lightweight LLMs
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.32909), Think Slow, Act Fast: Distilling Slow Frontier Agents for Dynamic Manipulation, [website](https://think-slow-act-fast.github.io/), [X · author: freezing simulation time to distill slow agents into fast policies](https://x.com/shaohua0116/status/2135900319028797884) (98 likes · 5,637 views · Dec 24, 2026)
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.33472), No Single Recipe: Agentic Configuration Selection for Post-Training Vision-Language-Action Policies
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.32725), WBC-Agent: Scaling Self-Improving Agents for Humanoid Whole-Body Control, [website](https://wbc-agent.github.io/), [GitHub](https://github.com/sihengz02/WBC-Agent)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.19](https://arxiv.org/abs/2612.32395), EvoDex: Unlocking Complex Dexterous Manipulation with Self-Evolving Agents, [website](https://matrix0721.github.io/Evodex_page/)
  **Task · Manipulation**

- [arXiv 2026.12.19](https://arxiv.org/abs/2612.32134), CodeMotion: Agentic, Teleop-Free Humanoid Loco-Manipulation Data Generation with Human Motion Priors
  **Task · Loco-Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.29980), InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.31059), ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution Feedback, [website](https://execworld.github.io/), [GitHub](https://github.com/ExecWorld/execworld)
  **Task · Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.31359), Mimic-Free Humanoid Loco-Manipulation via Agentic Reset Synthesis
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30834), ManiCycle: Closing the Loop on Policy Self-Improvement with Weight Editing, [website](https://manicycle.github.io/), [GitHub](https://github.com/ManiCycle/manicycle)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30328), Robot Design-and-Use Agent: Towards Autonomous Embodied Morphology-Control Co-Design for Modular Manipulators, [website](https://rdu-agent.github.io), [GitHub](https://github.com/MobileLLM/RDUA)
  **Task · Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.30158), Harnessing Frontier Models for Closed-Loop Driving, [website](https://torc-ai.github.io/DriveTutor), [GitHub](https://github.com/torc-ai/DriveTutor)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.27881), AutoGGO: LLM-Driven Auto Discovery of Guidance Graph for Lifelong Multi-Agent Path Finding
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.29497), Targeted Reinforcement Learning via Agentic Programmatic Exploration
  **Task · Loco-Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.29333), WISP: Dexterous Manipulation Policies from Scratch via Weight Space Programming
  **Task · Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28589), ReSoccer: Learning Generalized Humanoid Soccer Skills via Human-in-the-Loop Recursive Improvement, [website](https://rsi-humanoid-soccer.github.io/rsi_humanoid_soccer/), [GitHub](https://github.com/rsi-humanoid-soccer/rsi_humanoid_soccer)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28344), GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation?, [website](https://oscarhuangwind.github.io/GrimoDex/)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.16](https://arxiv.org/abs/2612.27557), Refit: LLM-Driven Adaptation of MAPF Algorithms to New Agent Models, [GitHub](https://github.com/eyal-weiss/refit)
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- 🌟[arXiv 2026.12.16](https://arxiv.org/abs/2612.27471), Scaling Unattended Evolution of Robot-Use Agents in the Real World, [website](https://hydrofoooil.github.io/COHERE/), [GitHub](https://github.com/PhysicalRSI/COHERE)
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26920), TrustIntervene: Certified Interventions via World Modeling for Real-Robot Agentic Reinforcement Learning
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26639), Explicit Intelligence: Scaling Real-Time and Closed-Loop Code-as-Policies for Robot Deployments
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26114), Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution, [website](https://jin-cao-tma.github.io/narcissus/), [GitHub](https://github.com/robota-ai/robota)
  **Task · Manipulation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.26856), GigaBrain-R0: Recursive Self-Improvement-Empowered Online RL for Precise Robotic Manipulation, [website](https://gigaai.cc/blog/gigabrain-r0)
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.25417), SkillGEM: Agentic Skill Discovery through Action-Effect Mining - A Case Study on Real-World Robot Garment Manipulation, [website](https://whiteeurya.github.io/SkillGEM/), [GitHub](https://github.com/WhiteEurya/SkillGEM)
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24939), RehearseBot: Specification-Grounded Rehearsal in Physical Sandboxes for Agentic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.23648), SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies
  **Task · Manipulation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22550), Agentic Controller Design from Quantitative and Natural-Language Feedback, [GitHub](https://github.com/my-rice/acta-agentic-control)
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.23185), Human, Meta-Human, Humanoid: One Small Step Toward Scaling Whole-Body Dexterous Humanoid Data from Third-Person Videos, [website](https://swjthedad.github.io/hmh/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21809), Policy-Conditioned Agentic Teaching: LLMs as Teachers that Improve VLA Performance at the Competence Frontier
  **Task · Manipulation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22108), Auto-Insert: A Code-as-Policies Framework for Contact-Rich Manipulation, [GitHub](https://github.com/dexmal/Auto-Insert)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.23116), AGCCD: Agentic Gripper and Controller Co-Design with Causal Failure Tracing, [website](http://agentic-design.github.io/), [GitHub](https://github.com/agentic-design/agentic-design.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21586), AstraForge: Continual Learning Capability Evolution by Efficient Weight Space Programming
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21440), WorldEdit: Agents Edit the Weights, a Differentiable World Model Checks and Refines Them
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.13](https://arxiv.org/abs/2612.20951), AGenCode: Agents Synthesize Generalizable Low-Level Code Policies for Dexterous Manipulation and Humanoid Control, [website](https://agencodeweb.github.io/), [GitHub](https://github.com/agencodeweb/agencodeweb.github.io)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.13](https://arxiv.org/abs/2612.20904), RTGR: Request, Teach, Ground, and Reuse for Agentic Robot Skill Learning through Kinesthetic Teaching, [website](https://rtgr-robot.github.io/), [GitHub](https://github.com/kaist-ami/RTGR)
  **Task · Manipulation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19868), Towards Physical Self-Augmentation in Agentic Robots: Artifact Creation for Everyday Interaction
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19550), DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills, [GitHub](https://github.com/XinChen-stars/demoevo-website)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.19363), Weight-Space Programming for Autonomous Driving: From Benchmarks to a Real Car
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.19314), Robotic Reward-R1: RL-Based Reward Model Training for World-Model-Driven VLA Policy, [website](https://huggingface.co/pkulium/RoboReward-R1)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18632), Closed-Loop Symbolic Cost Learning for Bimanual Trajectory Optimization
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18343), RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures, AAAI 2027, [website](https://mlpchenxl.github.io/risc-3d/)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.11](https://arxiv.org/abs/2612.18192), CoGrow: Agentic Co-Evolution for Mastering Long-Horizon Tasks, [GitHub](https://github.com/PKU-VaLuE-Lab/CoGrow)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18043), Practice to Recover, Learn to Practice: Recursive Self-Improvement of Assembly Recovery through Real-to-Sim Practice, [website](https://repract.github.io/)
  **Task · Manipulation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.17806), Sim-to-Real Policy Repair using Weight-Space Programming
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17072), From My Robot to Yours: Turning Local Experience into Transferable Robot Skills, [website](https://robot-opensauce.github.io), [GitHub](https://github.com/robot-opensauce/robot-opensauce.github.io)
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17324), PhysHow: Grounding Procedural Knowledge into Physical Experience, [website](https://physhow.github.io), [GitHub](https://github.com/PhysHow/physhow.github.io)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.16912), CodeScaff: From Agent-Written Programs to Zero-Shot Mobile Bimanual Visuomotor Policies, [website](https://123qwedsa123.github.io/CodeScaff/), [GitHub](https://github.com/123qwedsa123/CodeScaff)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16706), Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning
  **Task · Manipulation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.16385), DriveSurgeon: LLM Agents Repair Autonomous Driving Policies by Weight Space Editing, [GitHub](https://github.com/lzrbit/DriveSurgeon)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16265), Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14682), Loss Goes Down, the Robot Picks the Wrong Bowl: Embodied Priors Make Coding Agents Lifelong Robot Learners
  **Task · Manipulation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14417), Large Language Models Can Edit Robot Policies in Weight Space
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14294), The Missing Data for Human-Interactive Physical Intelligence: Wearable-Free Human Real2Sim2Real
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13474), CoEvoDAgger: A Self-Improving Agentic DAgger Framework for Robot Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.12289), AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing, [website](https://agentmimic.github.io/)
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.08](https://arxiv.org/abs/2612.13865), HARP: Hindsight Reflection Autonomously Improves Robot Policies, [website](https://harp-flute.github.io), [GitHub](https://github.com/harp-flute/harp-flute)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.08](https://arxiv.org/abs/2612.12927), Structured Experience Distillation for VLA Self-Improvement, [GitHub](https://github.com/NJU-RL/StED)
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10702), EMBODY: From Egocentric Human Demonstrations to Whole-Body Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10606), AgentDexSpan: Spanning Dexterous Manipulation via Agent-Explored Skill Bases
  **Task · Manipulation**

- 🌟[arXiv 2026.12.07](https://arxiv.org/abs/2612.10470), RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation, [website](https://adonis-galaxy.github.io/RoboCodeVerse/), [GitHub](https://github.com/Adonis-galaxy/RoboCodeVerse)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10458), Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10332), Code as DAgger: Teaching Robot Policies to Recover through Agentic Coding, [website](https://shunkaizhou.github.io/code-as-dagger/), [GitHub](https://github.com/ShunkaiZhou/code-as-dagger)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10313), PAGen: Policy-Aware Agentic 3D Scene Generation for Embodied Navigation, [website](https://doublebeta25.github.io/PAGen/)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.06](https://arxiv.org/abs/2612.10013), RoboProgress: Dense Reward Prediction with Spatio-Temporal Reasoning, [website](https://www.di.ens.fr/willow/research/roboprogress), [GitHub](https://github.com/paulpacaud/roboprogress)
  **Task · Manipulation**

- [arXiv 2026.12.05](https://arxiv.org/abs/2612.08837), RoboEden: Learning Reusable Robot Skills from Scene Observations through Self-Tasked Practice
  **Task · Manipulation**

- [arXiv 2026.12.05](https://arxiv.org/abs/2612.08766), Social Harness: Continual Self-Improvement for Robot Social Intelligence, [GitHub](https://github.com/mitmedialab/SocialHarness)
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.05](https://arxiv.org/abs/2612.08756), SteeringRSI: Self-Improving Steering for Persistent Deployment of Generalist Robot Policies, [website](https://rip4kobe.github.io/SteeringRSI/), [GitHub](https://github.com/RIP4KOBE/SteeringRSI)
  **Task · Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.06980), AutoStageRL: From Human Video to Long-Horizon Loco-Manipulation Across Embodiments
  **Task · Loco-Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.07080), BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies
  **Task · Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.07435), AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction, [website](https://agenthoi.github.io/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.08389), BeyondContact: Function-Aware Retargeting of Human-Object Interactions to Humanoids and New Objects, [website](https://daydreamer-f.github.io/BeyondContact/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.07980), AOPSI: Assisted On-Policy Self-Improvement for World Action Models
  **Task · Manipulation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.07934), Cléo: From Robot-Use To Robot-Dev Agents, [Project release 2026.12.02](https://cleo.blog/)
  **Task · Manipulation + Interaction & Collaboration**

- 🌟[arXiv 2026.12.04](https://arxiv.org/abs/2612.06920), Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics, [website](https://by-crux.github.io/thinking-faster/), [GitHub](https://github.com/By-Crux/thinking-faster)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.06259), Language to Co-Design (L2D): Towards Self Evolving Robots, [website](https://an-axolotl.github.io/Language-Co-Design/), [GitHub](https://github.com/An-Axolotl/Language-Co-Design)
  **Task · Locomotion & Navigation + Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.04896), PAT: A Local Physical Agent That Teaches Its Own VLA, [website](https://lukelin-web.github.io/pat-website/)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.05022), Diagnosis-Guided Recovery from Curriculum Stalls in Agentic Robot Reinforcement Learning, [website](https://huiyang0613.github.io/CADRE-page/), [GitHub](https://github.com/huiyang0613/CADRE)
  **Task · Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05579), Agentic Hill Climbing: Test-Time Policy Optimization for Robot Learning
  **Task · Manipulation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.06252), Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates, [GitHub](https://github.com/XinyueZhuXY/agentic-data-curation), [companion repository](https://github.com/YolandaXZhu/ARISE-harness), [X · author: ARISE rewrites executable policies from failure feedback across 54 tasks](https://x.com/YolandaXZhu/status/2138079670637940921) (281 likes · 14,617 views · Dec 30, 2026)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.06147), LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts, [website](https://bofangjia.github.io/LoopEngine/), [GitHub](https://github.com/BofangJia/LoopEngine)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.02](https://arxiv.org/abs/2612.03411), USDCraft v2: Self-Improving Physics-Typed Programmatic Modeling of Everyday Objects for Simulation, [GitHub](https://github.com/NVlabs/USDCraft)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.01893), KnowinAgent-for-RoboDojo Technical Report, [website](https://robo-harness.github.io/KnowinAgent-for-RoboDojo/), [GitHub](https://github.com/Robo-Harness/KnowinAgent-for-RoboDojo)
  **Task · Manipulation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.00846), ORCAs: Orchestrated Coding Agents for Scalable Demonstration Generation via Planning Program Synthesis
  **Task · Manipulation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.01632), Re-enact, Don't Reconstruct: Compiling Human Videos into Physically Grounded Humanoid Data
  **Task · Loco-Manipulation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.02290), GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots, [website](https://gigaevo-robotics.github.io)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.00939), Mixture of Policies: Routing Generalist, Specialist, and Self-Improving Policies for BEHAVIOR-1K 2026
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40568), LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics
  **Task · Manipulation**

- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.41502), SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning, [website](https://simscale-agentic.github.io/), [GitHub](https://github.com/ARISE-Initiative/simscale)
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41846), Harness²: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39816), Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware
  **Task · Manipulation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39595), Grounded Recursive Self-Improvement of Robot Agents
  **Task · Manipulation**

- 🌟[arXiv 2026.11.29](https://arxiv.org/abs/2611.39453), Demo2Skill: Equipping Robo-Use Agents with Dexterous Skills through Demonstration and Simulation, [website](https://orangerangeangenge.github.io/Demo2Skill), [GitHub](https://github.com/OrangeRangeAngeNge/Demo2Skill)
  **Task · Manipulation**

- [arXiv 2026.11.28](https://arxiv.org/abs/2611.38632), Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision, [website](https://iairplane.github.io/tactile_agent_page/)
  **Task · Manipulation**

- [arXiv 2026.11.28](https://arxiv.org/abs/2611.38523), MobileCopilot: A Domain-Specific Language Framework for Agentic Mobile Robot Design, [GitHub](https://github.com/MIT-CDFG/robotdsl-site)
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.27](https://arxiv.org/abs/2611.36808), Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents
  **Task · Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.36868), Gated Recursive Self-Improvement for Robot Policies: From Self-Practice to Program Adaptation
  **Task · Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37676), Structuring Robotic Harnesses Through Adversarial and Collaborative Play
  **Task · Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37700), RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation
  **Task · Loco-Manipulation**

- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36330), Unilateral Adoption of LLM-Written Policy Weights in a Multi-UAV Aerial Base Station Game
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36418), RoboExpand: A Real2Sim2Real Data Engine with Agentic Reconstruction and Multi-View Video Generation, [website](https://roboexpand.github.io/), [GitHub](https://github.com/RoboExpand/roboexpand.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34864), RePace: Reasoning about Demonstration Speedup for Faster Vision-Language-Action Policies
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33560), Skeptic: Grounding Failure Diagnosis for Robot Skill Discovery
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33739), RegHarness: Regulating What Code-as-Policy Agents Keep from Steps to Skills
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33915), SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation, [website](https://zeyangguan.github.io/SEEK-Agentic-Robot-Manipulation/)
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34416), CHASE: Curiosity-Guided Skill Acquisition for Embodied Task Execution
  **Task · Manipulation**
- 🌟[arXiv 2026.11.25](https://arxiv.org/abs/2611.34671), DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering, [GitHub](https://github.com/RobbinW/DemoFoundry)
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34675), RoboEvo²: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34884), FineDex: Bridging Fine-Grained Human-Object Interaction Generation to Dexterous Humanoid Manipulation, [GitHub](https://github.com/zyjOrz/FineDex)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32534), EmbodiedStudio: A Task-Driven Simulation Generation Platform for Embodied Learning and Evaluation, [GitHub](https://github.com/EmbodiedStudio/embodiedstudio.github.io)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.24](https://arxiv.org/abs/2611.32622), RoboRecast: Intent-Preserving Demonstration Augmentation via Diagnosis-Driven Optimization, [GitHub](https://github.com/zju3dv/RoboRecast)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.33144), PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.31894), RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32238), Boundary-Aware Policy Learning for Agent-Orchestrated Robot Manipulation, [GitHub](https://github.com/kaipengfang/bapl-agentic-manip)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32093), MARGIN: A Risk-Aware Agent for Robot Program Refinement
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31098), Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation
  **Task · Manipulation**
- 🌟[arXiv 2026.11.23](https://arxiv.org/abs/2611.31053), ReWeave: Emergent Physical Task Topologies for Embodied Harness Optimization and Cross-Task Meta-Distillation, [website](https://xuyicheng-zju.github.io/ReWeave/), [GitHub](https://github.com/xuyicheng-zju/ReWeave)
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30101), Agent on Guard: Self-Improving Runtime Intervention for Robust Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29800), Generating Safety-Critical Driving Scenarios from Role-Typed Signal Temporal Logic Specifications Drafted by Large Language Models
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29501), MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model, [GitHub](https://github.com/EmbodiedCity/MAWAM)
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27499), NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation, [website](https://daiguangzhao.github.io/NavRSI/), [GitHub](https://github.com/daiguangzhao/NavRSI)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27967), Task2Hand: A Contact-Grounded Skill for Parametric Dexterous-Hand Morphology Design
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27797), EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection, [website](https://evoter-project.github.io/), [GitHub](https://github.com/evoter-project/evoter-project.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27689), Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25529), CoachSI: Self-Improvement of Robot Policies with a Language Coach, [website](https://tlxhlll.github.io/CoachSI/)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25656), A²-VLA: Adapting Vision-Language-Action Policies to New Tools through Agentic Affordance Discovery
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26046), Agentic Scaling of Embodied Tasks in Simulation for Synthetic Data Collection and Policy Evaluation, [website](https://zxl502.github.io/AgenticTask/), [GitHub](https://github.com/ZXL502/AgenticTask)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26376), Alignment Drives Reuse: Learning Generalizable Robot-Use Agents from Heterogeneous Experience
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24077), AeroRSI: Recursive Self-Improvement for Aerial Vision-Language Navigation, [website](https://starsholic.github.io/AeroRSI/)
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.18](https://arxiv.org/abs/2611.23855), RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop, [website](https://ghadinehme.com/robobuilder.github.io/), [GitHub](https://github.com/ghadinehme/RoboBuilder)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23774), Improve How You Improve: Recursive Policy Self-Improvement for Zero-Shot Open-Vocabulary Multi-Object Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.21958), Weight-space programming for tractor guidance controller: large language models natively write neural network weights that steer a real tractor
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19081), RoboCoEvo: Expanding Robot Capabilities through Agent-Policy Co-Evolution
  **Task · Manipulation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19196), Ego2Sim2Humanoid: Agentic Real-to-Sim for Learning Loco-Manipulation VLAs without Robot Demonstrations, [website](https://robonana.github.io/ego2sim2humanoid/), [GitHub](https://github.com/robonana/ego2sim2humanoid)
  **Task · Loco-Manipulation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18176), ESI: An Embodied Self-Improvement Flywheel for LLM-VLA Agents, [GitHub](https://github.com/ZERITH-ZLab/ESI)
  **Task · Manipulation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.17619), TouchTwin: Scaling Human Touch Data via Real-to-Sim-to-Real, [GitHub](https://github.com/TouchTwin/touchtwin.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16872), ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience, [GitHub](https://github.com/acerobotics2025/ACE-CaP)
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17394), Agentic-Teacher: An Agentic Data Engine for Failure-Driven VLA Post-Training
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16246), What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16867), ControlHarbor: A Benchmark for Control Design by Coding Agents
  **Evaluation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=l0BBYNeW4A), ComDex: A Compositional Framework for Dexterity Learning from Offline Human Manipulation Videos
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.11941), Flip Anything with Agentic Robotics Self-Learning, [GitHub](https://github.com/BerkeleyAutomation/flipanything)
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13034), RoboACE: Adversarial Co-Evolution for Robot Self-Improvement
  **Task · Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.11894), Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading, [GitHub](https://github.com/adeeb10abbas/weightsmith)
  **Task · Manipulation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11509), Review the Episodes, Refine the Lessons: Simple Memory Evolution for Embodied Agents
  **Task · Manipulation**
- [arXiv 2026.11.07](https://arxiv.org/abs/2611.10510), ReSkill: Selective Self-Improvement for Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.07](https://arxiv.org/abs/2611.10748), REINS: A Self-Evolving Agent Harness for Real-Time Trajectory Planning, [GitHub](https://github.com/ZhihongCui/REINS)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.06](https://arxiv.org/abs/2611.09376), Can LLMs Debug Robots by Editing Their Weights?, [GitHub](https://github.com/jushengzhang/robot-weight-debugging)
  **Task · Manipulation**
- [arXiv 2026.11.06](https://arxiv.org/abs/2611.09030), A Controlled Study of Models, Skills, Feedback, and Curriculum in Agentic Robotics, [GitHub](https://github.com/graph-robots/graph-as-policy)
  **Task · Manipulation**
- [arXiv 2026.11.05](https://arxiv.org/abs/2611.08318), Learning the Task or Learning the Verifier? Rethinking Criteria Exposure in Embodied Self-Improvement
  **Evaluation**
- [arXiv 2026.11.03](https://arxiv.org/abs/2611.05368), GUILD: Guided Iterative Data Collection for Imitation Learning, [CoRL 2026](https://openreview.net/forum?id=6TXMWx1Wih), [website](https://UT-Austin-RobIn.github.io/guild2026/), [GitHub](https://github.com/UT-Austin-RobIn/guild2026)
  **Task · Manipulation**
- [arXiv 2026.11.03](https://arxiv.org/abs/2611.04974), LLMs as MDP Designers: A Dependency-Aware Agentic Framework for Automated Robot Policy Generation
  **Evaluation**
- [arXiv 2026.11.03](https://arxiv.org/abs/2611.05320), PyRUA-DataFarm: LLM Agent as a Cost-Efficient Teleoperator for Real-Ready Robot Data, [GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean)
  **Task · Manipulation**
- [arXiv 2026.11.02](https://arxiv.org/abs/2611.02691), Closing the Dynamics Gap through Self-Directed Robotic Interaction, [GitHub](https://github.com/cue-dynamics/cue-dynamics.github.io)
  **Task · Manipulation**
- [arXiv 2026.11.02](https://arxiv.org/abs/2611.02391), Late Autumn: LLM Agents Specialize a General Multi-Robot Planner for One Warehouse
  **Task · Interaction & Collaboration**
- [CoRL 2026.11](https://openreview.net/forum?id=gUSryIAaeN), TUTOR: Learning Recovery from Policy-Induced Deviations
  **Task · Manipulation**
- [arXiv 2026.10.30](https://arxiv.org/abs/2610.41868), META-Robot: Self-Cognition and Capability Scaling in Agentic Robots, [GitHub](https://github.com/neo866626-blip/META-Robot)
  **Evaluation**
- [arXiv 2026.10.30](https://arxiv.org/abs/2610.42141), RoboArchitect: Automating the Design of Robotic Agents with Persistent Memory, [GitHub](https://github.com/roboarchitect-ai/RoboArchitect)
  **Task · Manipulation**
- [arXiv 2026.10.29](https://arxiv.org/abs/2610.39180), EmbodiExp: Compositional Experience Transfer for Embodied Agents
  **Evaluation**
- [arXiv 2026.10.29](https://arxiv.org/abs/2610.39446), Ask to Evolve: A Unified Harness for Lifelong Embodied Navigation with Hybrid Action Space and Persistent Memory
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.28](https://arxiv.org/abs/2610.38388), ELEVATE: Agentic Controller Acquisition from Task Failure for Quadrupedal Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35051), VISTA: Active Exploration for Self-Improvement in Embodied Agents, [GitHub](https://github.com/AgenticEI/VISTA)
  **Task · Manipulation**
- [arXiv 2026.10.24](https://arxiv.org/abs/2610.33446), MOTIO: Agentic Skill Engineering for Reality-Grounded Humanoid Loco-Manipulation, [GitHub](https://github.com/IIIIQIIII/motio)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.29560), From VLM Planners to Robotic Agents: Self-Evolving Harnesses for History-Dependent Manipulation, [GitHub](https://github.com/StevenKKXS/SERA)
  **Task · Manipulation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.28893), Flexible Language-Guided Representation Editing for Adaptive Robot Behavior, [CoRL 2026](https://openreview.net/forum?id=OJkazbkLtE), [website](https://mit-clear-lab.github.io/FLEX/), [GitHub](https://github.com/MIT-CLEAR-Lab/FLEX)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.10.19](https://arxiv.org/abs/2610.26848), Where is Physical RSI capability from? An Observational Scaling Law of LLM-as-policy, [GitHub](https://github.com/PhysRSI-Eval/PhysRSI-Eval-code)
  **Evaluation**
- [arXiv 2026.10.18](https://arxiv.org/abs/2610.25114), Compile Once, Run Cheap: Frozen, Portable Skills for Embodied Agents, and What Recursive Self-Improvement Adds, [GitHub](https://github.com/Orillusion/embodied-skill-rsi)
  **Evaluation**
- [arXiv 2026.10.16](https://arxiv.org/abs/2610.23098), InstAgent: A Recursively Self-Improving Agent Operating System for Heterogeneous Robot Collaboration, [GitHub](https://github.com/hyangwork01/instagent)
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.16](https://arxiv.org/abs/2610.23288), CoEvolve: Self-Evolving Code Policies from Skills to Strategies for Humanoid Robots, [GitHub](https://github.com/Innovationlzc/CoEvolve)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.21621), SPEAR: Selective Preference Elicitation with Adaptive Rewards for VLM-Guided Robotic Manipulation, [GitHub](https://github.com/ZevinWu/spear-project)
  **Task · Manipulation**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.20474), AdaRSI: On-Demand Recursive Self-Improvement for Embodied Agents
  **Task · Manipulation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.18792), SEAR: Self-Evolving Agentic Robotics, [GitHub](https://github.com/Self-Evolving-Agentic-Robotics/SEAR)
  **Task · Manipulation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.18867), EmbodiedEvo: Self-Evolving Coding Agent For Physical Intelligence, [GitHub](https://github.com/Einsia/EmbodiedEvo)
  **Task · Manipulation**
- 🌟[arXiv 2026.10.12](https://arxiv.org/abs/2610.23973), REAP: Learning General Rearrangement Heuristics from Motion-Planner Feedback, [CoRL 2026](https://openreview.net/forum?id=PAX622BSf6), [code](https://github.com/elicited-preconditions/reap)
  **Task · Manipulation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.17174), Generative Flow on Symbolic Abstractions for Embodiment Capability Discovery, [CoRL 2026](https://openreview.net/forum?id=weyfPS89NJ), [website](https://www.youwei-yu.com/fosa), [GitHub](https://github.com/youwyu/FOSA)
  **Evaluation**
- [arXiv 2026.10.12](https://arxiv.org/abs/2610.17114), D-World: An Explicit World-Language-Action Model with Recursive Self-Improvement under Dual Control
  **Task · Manipulation**
- [arXiv 2026.10.11](https://arxiv.org/abs/2610.15814), ReTrace: Cross-Stage Failure Attribution for Self-Improving Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.10.11](https://arxiv.org/abs/2610.15782), Data-Centric Recursive Self-Improvement for Navigation via Policy-Synchronized Language-Action Dual Bootstrapping, [GitHub](https://github.com/OpenGVLab/RSI-Nav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.10.10](https://arxiv.org/abs/2610.14977), EnactOpt: Diagnosis-Guided Harness Evolution for Embodied Agents
  **Evaluation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12369), Embodied Turing Machines: Stateful Code for Robot Recursive Self-Improvement, [GitHub](https://github.com/etmcode-bit/etmcode-bit.github.io)
  **Task · Manipulation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10498), EmbodiedRSI: Active Continual Robot Learning Through Hypothesis-Guided Co-Evolution
  **Task · Manipulation**
- [arXiv 2026.10.07](https://arxiv.org/abs/2610.10479), Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies, [GitHub](https://github.com/HY-LiYihan/agentic_rsr)
  **Task · Manipulation**
- [arXiv 2026.10.06](https://arxiv.org/abs/2610.08432), EMHO: EMbodied Agent Harness Optimization via Experience Traces, [GitHub](https://github.com/hyunjung00/emho)
  **Evaluation**
- [arXiv 2026.10.06](https://arxiv.org/abs/2610.09228), Co-Evolving Robot Orchestrators and Policies through Deployment, [workshop](https://openreview.net/forum?id=UJHkYOreYB), [GitHub](https://github.com/XilunZhangRobo/robo-cop)
  **Task · Manipulation**
- [arXiv 2026.10.06](https://arxiv.org/abs/2610.07969), EmbodiedSmith: Scaling Embodied Data through Recursive Self-Improvement Flywheel in Simulation
  **Evaluation**
- [arXiv 2026.10.02](https://arxiv.org/abs/2610.02717), RoboBridge: A Self-Evolving Embodied Agent Framework for Sim-to-Real Transfer
  **Task · Manipulation**
- [arXiv 2026.10.02](https://arxiv.org/abs/2610.02788), Skill2Real: Agentic Skill Learning for Zero-Shot Sim-to-Real Robot Manipulation, [workshop](https://openreview.net/forum?id=52exBmCzDf), [GitHub](https://github.com/skill2real/skill2real.github.io)
  **Task · Manipulation**
- [arXiv 2026.10.02](https://arxiv.org/abs/2610.03476), MobiAgent: Dual-Loop Recursive Policy Self-Improvement for Long-Horizon Mobile Manipulation, [GitHub](https://github.com/kaiknower/MobiAgent)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.02](https://arxiv.org/abs/2610.03620), UniIntervene++: An Adaptive Intervention Agent for Efficient Real-World Reinforcement Learning, [GitHub](https://github.com/dannyyudong/An-Adaptive-Intervention-Agent-for-Efficient-Real-World-Reinforcement-Learning)
  **Task · Manipulation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.02196), InterEvolve: Test-Time Evolution of Reward Programs for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.02204), Reconstruct, Practice, Go Real: Guided Self-Improvement for Embodied Agents, [workshop](https://openreview.net/forum?id=RxO0XrZm0h)
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.39018), Make Code as Policy Great Again: Frontier Agents Write, Call, and Evolve Robot Tools, [GitHub](https://github.com/HexaFuture/URAI)
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.38905), EmbodiRSI: Recursive Self-Improvement for Data-Efficient Robot Adaptation
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.39304), Scale and Selection: What Makes Automatic Harness Evolution Work for Visual-Interface Robot Agents
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.40306), DynaHarness: A Dynamic Physical Harness for Self-Evolving Robot Agents, [GitHub](https://github.com/Denghaoyuan123/Dynaharness_page)
  **Task · Manipulation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.39207), ASENA: Self-evolving Agents for Embodied Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2609.38982), SimEX: Simulation-Integrated Robotics AutoResearch, [workshop](https://openreview.net/forum?id=Hpk5GERa1W), [GitHub](https://github.com/robo-simex/robo-simex.github.io)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.37519), Video2STL: Grounding VLM-Generated Temporal Specifications for Robot Learning
  **Evaluation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.37359), ENCORE: Few-Shot Agentic Discovery of Manipulation Strategies, [workshop](https://openreview.net/forum?id=9CSIakHmiD), [GitHub](https://github.com/YIFANK/encore)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.37583), RoboHarn-Evo: Evolving Hierarchical Physical Knowledge for Self-Improving Robotic Manipulation, [GitHub](https://github.com/RUCKBReasoning/RoboHarn-Evo)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.37810), Explore, Execute, Evolve: A Skill Acquisition and Reuse Loop for Embodied Agents, [GitHub](https://github.com/SII-dannyXSC/RoboSkill)
  **Task · Manipulation**
- [arXiv 2026.09.29](https://arxiv.org/abs/2609.38178), Skill-Space Shooting for Autonomous Robot Policy Improvement, [GitHub](https://github.com/UFishs/skill_space_shooting_code)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.34484), ARS: Agentic Reward System for Robot Learning, [GitHub](https://github.com/midea-ai/ars)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.35318), DexAgent: An Agentic Human2Sim2Robot Framework for Dexterous Manipulation with Self-Evolving Tool Library, [GitHub](https://github.com/dexagent1/DexAgent)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.36171), SkillWeaver: Agentic Exploration over Neural Interaction Skills for Scalable Robot Data Generation, [GitHub](https://github.com/Ada4321/SkillWeaver)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.34210), RLE-Bench: A Qualifying Exam for Coding Agents as Robot Learning Engineers, [workshop](https://openreview.net/forum?id=YxvA7kHDbK), [GitHub](https://github.com/RLE-Bench/RLE-Bench)
  **Evaluation**
- [arXiv 2026.09.26](https://arxiv.org/abs/2609.32698), SEES: A Self-Evolving Embodied System via Failure-Guided VLA Policy Adaptation
  **Task · Manipulation**
- [arXiv 2026.09.26](https://arxiv.org/abs/2609.32862), RoboFoundry: System-as-Policy Evolution for Self-Learning Embodied Agents, [GitHub](https://github.com/robofoundry2026/RoboFoundry)
  **Task · Manipulation**
- [arXiv 2026.09.25](https://arxiv.org/abs/2609.32069), Find Something You Can't Do: Agentic Real-World Reinforcement Learning for Self-Improving VLA Models, [GitHub](https://github.com/FangYzzz/FIND)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29204), AdaHVLA: Adaptive Harnesses for Long-Horizon Vision-Language-Action Execution, [GitHub](https://github.com/Haaareally/AdaHVLA-Adaptive_Harness_VLA)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29166), HarnessPAI: An Evolving Harness for Physical AI, [GitHub](https://github.com/Darwin-Agent/HarnessPAI)
  **Evaluation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.29394), RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning, [GitHub](https://github.com/Robo-Harness/racap)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.30249), RAPID: Robot Agentic Programming from Demonstrations, [workshop](https://openreview.net/forum?id=xQRzEp0Zhj), [GitHub](https://github.com/nature21/RAPID)
  **Task · Manipulation**
- [arXiv 2026.09.24](https://arxiv.org/abs/2609.30594), HuGo: LLMs as Whole-Body Policy Code Designers for Humanoid Loco-Manipulation, [GitHub](https://github.com/labicon/HuGo)
  **Task · Loco-Manipulation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.27308), EMBODIEDSWE: Coding Agents for Long Horizon Dexterous Robotics, [workshop](https://openreview.net/forum?id=3c1CfvfHa7), [GitHub](https://github.com/EmbodiedSWE/EmbodiedSWE)
  **Task · Manipulation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.31760), What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery
  **Evaluation**
- [arXiv 2026.09.22](https://arxiv.org/abs/2609.26499), Generalizing Manipulation Skills with a Local Coding Agent, [GitHub](https://github.com/rtalwar2/agentic-coding-for-robot-manipulation)
  **Task · Manipulation**
- [arXiv 2026.09.21](https://arxiv.org/abs/2609.24631), From Semantic Decisions to Feasible Trajectories: Self-Evolving LLM-Guided Optimal Control for Narrow-Space Parking
  **Task · Locomotion & Navigation**
- [arXiv 2026.09.21](https://arxiv.org/abs/2609.24563), ARSTAG: An Agentic Real2Sim2Real System for Task-Specific Robot Data Generation, [GitHub](https://github.com/boweili666/ARSTAG)
  **Task · Manipulation**
- [arXiv 2026.09.18](https://arxiv.org/abs/2609.21319), LEMCA: LLM-Guided Synthesis of Efficient Mode-Switching Control Architectures, [CoRL 2026](https://openreview.net/forum?id=802PZFmFGd), [website](https://lemca-robotics.github.io/), [GitHub](https://github.com/lemca-robotics/lemca-robotics.github.io)
  **Evaluation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20056), MAGMA-GEN: Validated Recovery Supervision from Ambiguous Failures via Counterfactual Re-Execution, [CoRL 2026](https://openreview.net/forum?id=r7ZN8cPEcj), [GitHub](https://github.com/MAGMA-rob/magma-gen)
  **Task · Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.19906), Learning and Transferring Closed-Loop Robot Software
  **Task · Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20582), V2-STRep: VLM-Grounded Structured Task Representations for Reusable Robot Skills Acquired from Generated Videos, [GitHub](https://github.com/TUWIEN-ASL/V2-STRep)
  **Task · Manipulation**
- [arXiv 2026.09.09](https://arxiv.org/abs/2609.09808), GTA-2: A Multi-VLM Framework for Synthesizing Robot Manipulation Skills via Grounded Task Axes, [GitHub](https://github.com/gta2-project/GTA-2)
  **Task · Manipulation**
- [arXiv 2026.09.09](https://arxiv.org/abs/2609.10873), When Validation Stops Learning: Auditing Update Admission for Continual Embodied Agents, [GitHub](https://github.com/Quinn-Ma/when-validation-stops-learning)
  **Task · Manipulation**
- [arXiv 2026.09.04](https://arxiv.org/abs/2609.05133), A Schema Bounded Language Model for Refining Robot Policies Without Destabilizing Local Learning
  **Task · Locomotion & Navigation**
- [arXiv 2026.08.31](https://arxiv.org/abs/2608.31167), SUN: Agentic Robot Policy Learning with Persistent Task Programs
  **Task · Manipulation**
- [arXiv 2026.08.20](https://arxiv.org/abs/2608.19891), EXIMO: VLM Guided Exploration of VLA Policies
  **Task · Manipulation**
- [arXiv 2026.08.18](https://arxiv.org/abs/2608.18227), Revisiting the "Push-T" Robot Manipulation Task with Agentic Robotics
  **Task · Manipulation**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.16590), Zetta ζ: An Efficient Closed-Loop Embodied Harness for Self-Evolving Physical Intelligence, [GitHub](https://github.com/air-embodied-brain/Zetta-Embodiment)
  **Task · Manipulation**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.17209), Teach and Grow: An Agent-Centered Architecture for General Robot Learning, [GitHub](https://github.com/IRMVLab/TGL)
  **Task · Manipulation**
- [arXiv 2026.08.14](https://arxiv.org/abs/2608.14944), SkillComposer: Learning Reusable Skills for Natural-Language Robot Programming
  **Evaluation**
- [arXiv 2026.08.11](https://arxiv.org/abs/2608.11350), Self-Evolving Embodied Agents via Skill-Harness Evolution
  **Evaluation**
- [arXiv 2026.08.04](https://arxiv.org/abs/2608.03387), RoboReact: Agentic Skill Distillation from Generated Egocentric Videos for Generalizable Whole-Body Manipulation, [GitHub](https://github.com/RoboReact/RoboReact.github.io)
  **Task · Manipulation**
- [arXiv 2026.08.02](https://arxiv.org/abs/2608.07555), You Don't Need To Stay in The Loop: An Agentic Robotics Loop for Robot-Policy Improvement
  **Evaluation**
- [arXiv 2026.07.29](https://arxiv.org/abs/2607.26809), Practice Makes Policies: Bootstrapping and Consolidating Robotic Capabilities from Zero Human Demonstrations, [GitHub](https://github.com/hero-agent/hero-agent.github.io)
  **Task · Manipulation**
- [arXiv 2026.07.26](https://arxiv.org/abs/2607.23784), A Few Words Go a Long Way: Language Guided Robot Policy Synthesis, [workshop](https://openreview.net/forum?id=cRzAMT2Jll), [GitHub](https://github.com/robo-architect/architect-franka)
  **Task · Manipulation**
- [arXiv 2026.07.24](https://arxiv.org/abs/2607.22832), MEMENTO: Memory-Guided Memetic Code-as-Policy Evolution, [GitHub](https://github.com/sygkounas/MEMENTO)
  **Task · Manipulation**
- [arXiv 2026.07.15](https://arxiv.org/abs/2607.13818), Learning Robust Execution in Robotic Manipulation with Agentic Reinforcement Learning
  **Task · Manipulation**
- [arXiv 2026.07.15](https://arxiv.org/abs/2607.14047), Zero2Skill: Bootstrapping Robot Skills through Autonomous Data Collection, Training, and Deployment, [GitHub](https://github.com/open-gigaai/Zero2Skill)
  **Task · Manipulation**
- [arXiv 2026.07.06](https://arxiv.org/abs/2607.05369), GaP: A Graph-as-Policy Multi-Agent Self-Learning Harness For Variational Automation Tasks, [GitHub](https://github.com/graph-robots/graph-as-policy)
  **Evaluation**
- [arXiv 2026.07.01](https://arxiv.org/abs/2607.01111), FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement, [CoRL 2026](https://openreview.net/forum?id=7jMlaTLtAc), [website](https://hoar012.github.io/FAR-Project), [GitHub](https://github.com/Hoar012/FAR)
  **Task · Manipulation**
- [arXiv 2026.06.30](https://arxiv.org/abs/2607.00272), ASPIRE: Agentic /Skills Discovery for Robotics, [workshop](https://openreview.net/forum?id=LDd7VM2doA), [GitHub](https://github.com/NVlabs/ASPIRE)
  **Task · Manipulation**
- [arXiv 2026.06.29](https://arxiv.org/abs/2606.30111), Automating the Design of Embodied Agent Architectures, [GitHub](https://github.com/jianzhou0420/AgentCanvas)
  **Evaluation**
- [arXiv 2026.06.26](https://arxiv.org/abs/2606.28237), Unleashing Infinite Motion: Scaling Expressive Quadrupedal Motion via Generative Video Priors, [CoRL 2026](https://openreview.net/forum?id=oias4zZRUn), [GitHub](https://github.com/Amap-Robotics/Quad-Imaginarium)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.18](https://arxiv.org/abs/2606.19980), ENPIRE: Agentic Robot Policy Self-Improvement in the Real World, [GitHub](https://github.com/NVlabs/ENPIRE)
  **Task · Manipulation**
- [arXiv 2026.06.17](https://arxiv.org/abs/2606.19419), Playful Agentic Robot Learning, [GitHub](https://github.com/Playful-RATs/RATs)
  **Task · Manipulation**
- [arXiv 2026.06.16](https://arxiv.org/abs/2606.18328), Recover, Discover, Plan: Learning Skills and Concepts from Robot Failures, [CoRL 2026](https://openreview.net/forum?id=HuFkyUA5RR), [website](https://jaraxxus-me.github.io/ReSYNC/), [GitHub](https://github.com/Jaraxxus-Me/ReSYNC)
  **Evaluation**
- [arXiv 2026.06.16](https://arxiv.org/abs/2606.18247), Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement, [GitHub](https://github.com/princeton-prism/veritas)
  **Task · Manipulation**
- [arXiv 2026.06.10](https://arxiv.org/abs/2606.12372), UniIntervene: Agentic Intervention for Efficient Real-World Reinforcement Learning, [GitHub](https://github.com/Denghaoyuan123/UniIntervene)
  **Task · Manipulation**
- [arXiv 2026.06.08](https://arxiv.org/abs/2606.09630), ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies
  **Task · Manipulation**
- [arXiv 2026.06.07](https://arxiv.org/abs/2606.08610), HARBOR: A Harness Framework for Agentic Robot Reinforcement Learning, [GitHub](https://github.com/supersglzc/harbor-rl)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.06.06](https://arxiv.org/abs/2606.08102), Continual Quadruped Robots Coordination via Semantic Skill Discovery, [CoRL 2026](https://openreview.net/forum?id=2xR8oasJuM), [website](https://conquer-project.pages.dev/)
  **Task · Interaction & Collaboration**
- [arXiv 2026.06.03](https://arxiv.org/abs/2606.05395), VASO: Formally Verifiable Self-Evolving Skills for Physical AI Agents
  **Evaluation**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.03963), AgenticRL: Agentic Reinforcement Learning with Self-Refinement for Complex UAV Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.28](https://arxiv.org/abs/2605.29864), LLM-Guided Future Hypotheses for Horizon-Aware Exploration in Multi-Step Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.05.21](https://arxiv.org/abs/2605.22896), Agentic-VLA: Efficient Online Adaptation for Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.05.18](https://arxiv.org/abs/2605.18729), Robo-Cortex: A Self-Evolving Embodied Agent via Dual-Grain Cognitive Memory and Autonomous Knowledge Induction
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.12](https://arxiv.org/abs/2605.11665), Nautilus: From One Prompt to Plug-and-Play Robot Learning, [GitHub](https://github.com/YufengJin/nautilus)
  **Evaluation**
- [arXiv 2026.05.12](https://arxiv.org/abs/2605.11859), EvoNav: Evolutionary Reward Function Design for Robot Navigation with Large Language Models
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.11](https://arxiv.org/abs/2605.10332), EmbodiSkill: Skill-Aware Reflection for Self-Evolving Embodied Agents, [GitHub](https://github.com/air-embodied-brain/EmbodiSkill)
  **Evaluation**
- [arXiv 2026.04.24](https://arxiv.org/abs/2604.22199), An LLM-Driven Closed-Loop Autonomous Learning Framework for Robots Facing Uncovered Tasks in Open Environments
  **Evaluation**
- [arXiv 2026.04.15](https://arxiv.org/abs/2604.13533), Evolvable Embodied Agent for Robotic Manipulation via Long Short-Term Reflection and Optimization
  **Task · Manipulation**
- [arXiv 2026.04.10](https://arxiv.org/abs/2604.09036), V-CAGE: Vision-Closed-Loop Agentic Generation Engine for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.04.09](https://arxiv.org/abs/2604.08664), GenPHRI: Agentic Generative Simulation for Physical Human-Robot Interaction, [GitHub](https://github.com/RCHI-Lab/gen_phri)
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.03](https://arxiv.org/abs/2604.02812), Learning Structured Robot Policies from Vision-Language Models via Synthetic Neuro-Symbolic Supervision
  **Evaluation**
- [arXiv 2026.03.28](https://arxiv.org/abs/2603.27416), Agent-Driven Autonomous Reinforcement Learning Research: Iterative Policy Improvement for Quadruped Locomotion
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.23](https://arxiv.org/abs/2603.22118), Programming Manufacturing Robots with Imperfect AI: LLMs as Tuning Experts for FDM Print Configuration Selection
  **Evaluation**
- [arXiv 2026.03.17](https://arxiv.org/abs/2603.16065), Large Reward Models: Generalizable Online Robot Reward Generation with Vision-Language Models, [GitHub](https://github.com/physical-superintelligence-lab/Large-Reward-Models)
  **Task · Manipulation**
- [arXiv 2026.03.12](https://arxiv.org/abs/2603.11558), RoboClaw: An Agentic Framework for Scalable Long-Horizon Robotic Tasks, [GitHub](https://github.com/RoboClaw-Robotics/RoboClaw)
  **Task · Manipulation**
- [arXiv 2026.03.09](https://arxiv.org/abs/2603.08260), Seed2Scale: A Self-Evolving Data Engine with Parallel Worlds Expansion for Scalable Robot Learning, [GitHub](https://github.com/terminators2025/Seed2Scale.github.io)
  **Evaluation**
- [arXiv 2026.03.06](https://arxiv.org/abs/2603.06842), RoboCritics: Enabling Reliable End-to-End LLM Robot Programming through Expert-Informed Critics, [GitHub](https://github.com/Wisc-HCI/RoboCritics)
  **Evaluation**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.02623), Uni-Skill: Building Self-Evolving Skill Repository for Generalizable Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.03.03](https://arxiv.org/abs/2603.04466), Act-Observe-Rewrite: Multimodal Coding Agents as In-Context Policy Learners for Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.02.28](https://arxiv.org/abs/2603.00455), Test-Driven Agentic Framework for Reliable Robot Controller
  **Evaluation**
- [arXiv 2026.02.22](https://arxiv.org/abs/2602.19313), TOPReward: Token Probabilities as Hidden Zero-Shot Rewards for Robotics, [CoRL 2026](https://openreview.net/forum?id=ZDnuAR0GMn), [GitHub](https://github.com/TOPReward/TOPReward)
  **Task · Manipulation**
- [arXiv 2026.02.12](https://arxiv.org/abs/2602.12065), Scene2Demo: Self-Evolving Embodied Data Generation via Object-Action Graph, [GitHub](https://github.com/scene2demo-anon/scene2demo-anon.github.io)
  **Task · Manipulation**
- [arXiv 2026.02.10](https://arxiv.org/abs/2602.10116), SAGE: Scalable Agentic 3D Scene Generation for Embodied AI, [GitHub](https://github.com/NVlabs/sage)
  **Task · Manipulation**
- [arXiv 2026.02.06](https://arxiv.org/abs/2602.06366), Towards Adaptive Environment Generation for Training Embodied Agents
  **Evaluation**
- [arXiv 2026.01.28](https://arxiv.org/abs/2602.15872), MARVL: Multi-Stage Guidance for Robotic Manipulation via Vision-Language Models
  **Task · Manipulation**
- [arXiv 2025.11.28](https://arxiv.org/abs/2511.23143), Automated Generation of MDPs Using Logic Programming and LLMs for Robotic Applications
  **Task · Interaction & Collaboration**

## Agent Learns to Be Robot

The model that reasons about the task is trained to produce robot actions or executable action programs.

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50662), StateKV: Visibility-Aware KV Cache Management for Vision-Language-Action Policies
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50536), FlowTether: Online Policy Distillation for Flow-Matching Vision-Language-Action Models under Nested Drift
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50474), L$^2$WAM: Looped Latent World Action Models with Warm-Start Replanning for Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50057), RoboLesson: Closing the Learning Loop for Robot-Use Agents via Adaptive Curricula
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49933), KineBridge-WAM: Bridging 3D Scene Geometry with Robot Actions via Kinematic 3D Velocity for Occlusion-Robust World Action Models
  **Task · Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49918), From Actions to Consequences: Consequence-Grounded Action Latents with Test-Time Alignment for Robot Policies
  **Task · Manipulation**

- [Project release 2026.12.30](https://sparta.blog/), SPARTA: Scaling RL Post-Training for Open Robot-Use Agents, [X · author: pure simulation RL for executable robot-use programs and zero-shot hardware transfer](https://x.com/xiuyu_l/status/2138412880374665321) (724 likes · 245,471 views · Jan 1, 2027)
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48464), Successor Targets for Representation Alignment in Decoder-Free World Models
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48085), WeaveWAM: Weaving Public Human and Robotic Data into a Causal World Action Model, [website](https://guanjiechen118.github.io/WeaveWAM), [GitHub](https://github.com/guanjiechen118/WeaveWAM)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48061), LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models, [GitHub](https://github.com/ChengenXie/LaGym)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47704), TideWAM: A Lightweight World-Action Model with Dynamic Memory Routing for Robotic Manipulation
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47702), Second Nature: Consolidating Experience and Reasoning into the Habits of a Robot-Use Agent, [GitHub](https://github.com/NorwegianSmokedSalmon/Second-Nature)
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48731), VisionCoder: Reinforcing Physical Understanding by Reconstructing the World as Executable Code
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48670), ICLDuo: Dual-System Robotic In-Context Learning via Human-to-Robot Video Translation, [GitHub](https://github.com/jobswei/ICLDuo)
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47745), IRL4IDM: Inverse Reinforcement Learning for Inverse Dynamics Model in Video Generative Robot Planner, IROS 2026
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.49170), Neso-Flash: Decoupling Thinking and Acting for Fast Robot-Use Agent
  **Task · Manipulation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.47872), BasisMerge: Continual Merging of Vision-Language-Action Policies with Protected Singular Subspaces, [website](https://basismerge.github.io), [GitHub](https://github.com/haochidedongxi/basismerge)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.49210), Ora: Real-Time, Long-Context Robot Intelligence, [website](https://ora-omni.github.io), [GitHub](https://github.com/amazon-far/Ora)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.45950), From In-Distribution to Out-of-Distribution: Rethinking Inference and RoPE in World-Action Models, AAAI 2027
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46308), Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation, [website](https://robota-ai.github.io/robota-pd), [GitHub](https://github.com/robota-ai/robota)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46477), When the Gate Does Not Gate: Bounded Memory Injection with Normalized Direction for Vision-Language-Action Models
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46574), RegICL: In-Context Robot Learning with Region-Level Retrieval
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46840), InstantWAM: Instant World Action Model via Asymmetric One-Step Decoding, ICLR 2027
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46910), RoboX: Scaffolding End-to-End Training for Robot Manipulation Agents
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46953), ReCAST-WAM: Rethinking Conditioning and Supervision Targets for Robust World-Action Modeling
  **Task · Manipulation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.47164), WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations, [website](https://worv-ai.github.io/worv-0), [GitHub](https://github.com/worv-ai/WoRV-0)
  **Task · Manipulation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46225), ED-WAM: Execution-Aware Adaptive Denoising for World Action Models, [website](https://dammongao.github.io/ed-wam), [GitHub](https://github.com/DAMMONGAO/ed-wam)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.46000), Accelerating World Action Models at Test Time via Parallel Sampling, [GitHub](https://github.com/liu-yuanzhe/DASH)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44398), Mochi 2: Scaling Next-Frame Prediction for Generalist Robot Intelligence, [website](https://www.genmo.ai/blog/mochi2)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44292), AeroEVA: Unified World Modeling and VLM Policy Learning for Embodied Aerial Search, ICLR 2027, [website](https://humblegamer.github.io/aeroeva)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45239), OmniRUA: A Unified Model for Real-Time and Full-Duplex Robot-Use Agents, [website](https://boss-server-ops.github.io/OmniRUA-Page), [GitHub](https://github.com/boss-server-ops/OmniRUA)
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45266), LARGE-TRE: Robot Task Planning with Behavior Trees through Large Language Model Fine-Tuning and Genetic Programming
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44337), DM1-Flash: Towards Dexterous Intelligence, [GitHub](https://github.com/dexmal/opendm)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44628), GoodRUA: A Practical Recipe for Efficient Post-Training of Robot-Use Agents
  **Task · Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45317), η₀-RL Towards General Embodied Intelligence, [website](https://openmoss.ai/OpenETA-RL/), [GitHub](https://github.com/OpenMOSS/OpenETA-RL)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.45377), PodeRUA: Pointing and Coding Turn Small VLMs into Robot-Use Agents
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44926), Kinvas: Grounding World Action Models with Kinematic Canvases, [website](https://wrchen530.github.io/kinvas)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44619), Inverse Forcing for World Action Modeling, [website](https://fudancvl.github.io/robotics/inverse-forcing/), [GitHub](https://github.com/FudanCVL/Inverse-Forcing)
  **Task · Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44425), Hi-AM: Efficient World-Action Modeling for Humanoid Loco-Manipulation
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44304), Paidex: Dense Interaction Caption is All You Need, [website](https://primotion-ai.github.io/Paidex), [GitHub](https://github.com/primotion-ai/Paidex)
  **Task · Manipulation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.44021), IntentRecall: Grounding Instructions in Pixels and Paths through Revisable Memory
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43483), Ananke-WorldModel via Contractive 4D Lorentz Dynamics
  **Task · Manipulation + Locomotion & Navigation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43249), DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42894), AerialWAM: Reconstructive Aerial World Action Model for Open-world Semantic-level Object-goal Search
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42918), AnchorWAM: Imagining Key Events for Faster and Reliable Robotic Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.26](https://arxiv.org/abs/2612.43021), MidRobo: Verifiable Data Synthesis and Mid-Training for Embodied Coding Agents, [website](https://humyushi.github.io/MidRobo), [GitHub](https://github.com/HumyuShi/MidRobo)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42510), Narua-0: An Agentic-Native Model for Embodied Navigation, [GitHub](https://github.com/Evoverse-Lab/Narua-0)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42508), RoboTisan: Robotic English-Wheel Forming with Vision-Language Planning and Online Adaptation, [website](https://jasonshiii.github.io/RoboTisan)
  **Task · Manipulation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42716), BIRD: On-Policy Reasoning Distillation for Efficient Embodied AI
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.42047), Teaching World Action Models to Put the Future into Words
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40159), UniTWM: Unified Target-Centric World Modeling for Embodied Visual Tracking, [website](https://zjnhfut.github.io/unitwm)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40194), VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB, [website](https://yanty123.github.io/voxwam), [GitHub](https://github.com/yanty123/voxwam)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40588), JASPER: Joint Action-State Prediction with Embedding Regularization, [website](https://sentience.run/jasper), [X · author: attending to imagined futures during action generation](https://x.com/abhishekX697/status/2135571128760623309) (201 likes · 21,906 views · Dec 28, 2026)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40603), GRAM: Geometric Relational Action Model for Robotic Manipulation, [website](https://xpeng-robotics.github.io/gram)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40741), R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41448), Motion World Models for Robot Control, [website](https://lostxine.github.io/MWMs), [GitHub](https://github.com/LostXine/MWMs)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40282), Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40976), η₀: On the Emergence of Robot Use Capabilities in Agentic Models, [website](https://openmoss.ai/OpenETA/index.html), [GitHub](https://github.com/OpenMOSS/OpenETA)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41437), RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents, [website](https://rua-r1.github.io/), [code](https://github.com/RLinf/RLinf/tree/reproduce/rua-r1), [GitHub](https://github.com/RLinf/RLinf)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39232), Learning to Dynamically Ground Human Demonstrations for In-Context Robot Learning, [website](https://ducksq-bit.github.io/DIG-website), [GitHub](https://github.com/DuckSQ-BIT/DIG)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39819), SSPARC: Stable Streaming Parallel Text-to-Motion Humanoid Robot Controller, [website](https://rcl-robotics.github.io/ssparc-project/), [GitHub](https://github.com/RCL-Robotics/SSPARC_Pub)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38127), Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN, RoboWorld Challenge 2026 Track 2 (HA-VLN 2.0)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38446), JevBot: Embodied Decision Models as Efficient Robot-Use Agents, [website](https://aigeeksgroup.github.io/JevBot/), [GitHub](https://github.com/AIGeeksGroup/JevBot)
  **Task · Manipulation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.39169), MARPLE: Large Language Models Are Scalable Robot Policy Learners
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36646), Grounding Visual Evidence for Long-Range Language-Conditioned Navigation, ICLR 2027
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.37792), NavInOne: Joint Capability Learning for Sequential Multi-Object Navigation, [website](https://opensensenova.github.io/NavInOne/), [GitHub](https://github.com/OpenSenseNova/NavInOne)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36909), Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation, [website](https://gergi.tech/rawd)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36461), FlashRobo: Your VLM is a Robot Policy via Real-Time Reasoning, [Project release 2026.12.04](https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf), [website](https://xiyuanyang45.github.io/FlashRobo/), [GitHub](https://github.com/xiyuanyang45/FlashRobo)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37273), LatentTrack: Structured Latent Reasoning for Embodied Visual Tracking, [GitHub](https://github.com/TangYuan96/LatentTrack_project_page)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36153), Vision-Language-Action Models are Inherent Verifiers: Test-Time-Scaling via Likelihood-Based Visual Prompting
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36166), MemSeek: Learning Whole-Body Search and Spatial-Memory Recall for Humanoid VLAs, [website](https://dscho1234.github.io/MemSeek/)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36200), SkyWard: Learning Visual Lookahead Risk When Local Geometry Fails in UAV-VLN
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36341), Visual Memory as Evidence: Persistent Task-State Reasoning in World-Action Models
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.33969), Let Tokens Compete Across Frames: Event-Structured Visual Memory Compression for VLN
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34667), Angular Low-Frequency Modeling and Action Refinement for General Vision-and-Language Navigation
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35707), RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs, [GitHub](https://github.com/bimalmagar10/rt-glance)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.33800), Scaling Robotic Problem Solving Agents through RL in Programmable Physical Worlds, [website](https://umass-embodied-agi.github.io/PRIME/), [GitHub](https://github.com/UMass-Embodied-AGI/PRIME), [X · author: programmable task worlds and executable action programs](https://x.com/gan_chuang/status/2135437854775926853) (101 likes · 4,669 views · Dec 24, 2026)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.35146), Datum: A Simple yet Surprisingly Strong Baseline for Native Robot-Use Agents, [GitHub](https://github.com/bennidict23/Datum-4B)
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.32773), NeSyKC: Neurosymbolic Knowledge Compilation For Lifelong Learning Embodied Agents, NeurIPS 2026 Spotlight
  **Task · Manipulation**

- [arXiv 2026.12.20](https://arxiv.org/abs/2612.33253), NoteVLA: Vision Language Models That Take Notes for Non-Markovian Manipulation Tasks, [website](https://notevla-proj.github.io/), [GitHub](https://github.com/notevla-proj/notevla-proj.github.io)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.20](https://arxiv.org/abs/2612.33213), Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion, [website](https://movens-live.github.io/), [GitHub](https://github.com/yediong/Movens-Live)
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.19](https://arxiv.org/abs/2612.32213), Which Embodied Reasoning Fields Matter? An Intervention-Guided Compact Textual Interface for VLAs
  **Task · Manipulation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30215), WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents, [GitHub](https://github.com/ZYT-AIM/WorldWalker)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.31345), AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning, [website](https://auro-rua.github.io/)
  **Task · Manipulation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.30970), Onboard 3D Spatial Reasoning for Safe and Interactive Language-Guided UAV Planning
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28879), Native-RUA: Learning to Use Robots Beyond Action Policies
  **Task · Manipulation**

- 🌟[arXiv 2026.12.17](https://arxiv.org/abs/2612.29072), PEAR-Go: Learning to Use Robots Efficiently, [GitHub](https://github.com/czg1225/PEAR-Go)
  **Task · Manipulation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24106), Learning to Understand Specified 3D Coordinate Systems for Spatial Reasoning and Action
  **Task · Manipulation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22941), Scaling Native Robot Use in Foundation Models from Pre-Training to Real-Time Deployment, [website](https://manyuan97.github.io/spar/), [GitHub](https://github.com/manyuan97/spar)
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21840), Think Faster, Act Better: Scaling Down Tool-Free Robot-Use Agents
  **Task · Manipulation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21448), Reasoning, Planning, Action: Physical-structured reasoning and dynamic planning for Articulated Object Manipulation Policy Learning
  **Task · Manipulation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.21380), DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models, [website](https://drivedistill.github.io/), [GitHub](https://github.com/jehrenstonemann/DriveDistill)
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.11](https://arxiv.org/abs/2612.18627), Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces, [website](https://lento-1.github.io/), [GitHub](https://github.com/RLinf/RPent)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.11](https://arxiv.org/abs/2612.18219), ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation, [GitHub](https://github.com/shannanshouyin/ST2Nav)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17172), PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent, [website](https://dagroup-pku.github.io/PyRUA-Lean/coder/), [GitHub](https://github.com/DAGroup-PKU/PyRUA-Lean)
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16356), Unified-RUA: Unifying Multimodal Reasoning and Continuous Trajectory Generation in a Robot-Use Agent
  **Task · Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16334), STARFlow Policy: Learning Robot Actions with Normalizing Flows, [GitHub](https://github.com/starflow-policy/starflow-policy.github.io)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.17748), NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.14725), See Together, Understand Better, Drive Smarter: A Vision-Language Reasoning and Planning Benchmark for Cooperative Autonomous Driving
  **Task · Locomotion & Navigation + Interaction & Collaboration**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.15470), Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use, [GitHub](https://github.com/manifoldai-research/phycoder)
  **Task · Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10940), OneExo: From One Demonstration to Generalizable Humanoid Loco-Manipulation with Exocentric Imagination
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.07](https://arxiv.org/abs/2612.10741), WE-Dream: Generalizable Humanoid World-Action Models with Latent-Action Pretraining and Routed Attention, [website](https://yuewangwe.github.io/WE-Dream/), [GitHub](https://github.com/YueWangWE/WE-Dream)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.12202), Listen, Speak, and Move: Controllable Whole-Body Conversational Interaction from Avatars to Humanoids, [website](https://listen-speak-move.github.io), [GitHub](https://github.com/Listen-Speak-Move/listen-speak-move.github.io)
  **Task · Interaction & Collaboration**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.06901), Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs, [website](https://jacobyeung.org/clutch)
  **Task · Locomotion & Navigation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05163), From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training
  **Task · Manipulation + Locomotion & Navigation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.05733), Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models, [GitHub](https://github.com/adaptive-vla-reasoning/adaptive-vla-reasoning)
  **Task · Manipulation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.06021), Fast-RUA: Post-Training a Real-Time Robot-Use Agent, [GitHub](https://github.com/roboterax/Fast-RUA)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.03](https://arxiv.org/abs/2612.06090), SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning, [GitHub](https://github.com/Sage-PhysicalAI/SageVLA-A-series)
  **Task · Manipulation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.03209), AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models
  **Task · Manipulation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.03534), LongContextVLA: Scaling Robot Memory to Hundreds of Images via Reasoning, [website](https://jwbkim.github.io/longcontextvla/), [GitHub](https://github.com/jwbkim/longcontextvla-code)
  **Task · Manipulation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.04358), SomaWAM: Learning How the Body Meets the World, [website](https://wang-yinxi.github.io/SomaWAM/)
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.02](https://arxiv.org/abs/2612.03077), On-Policy Distillation for Compact VLM Planners in Physical Harnesses, [GitHub](https://github.com/LilRodriguez/opd4phyAgent)
  **Task · Manipulation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.02557), Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning
  **Task · Manipulation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41797), RoMA: VLM as Universal Robot Policy via Environment Scaling, [website](https://vlm-as-policy.github.io/RoMA)
  **Task · Manipulation**
- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39553), AWAM-0: Agentic World Action Model for Embodied Intelligence, [GitHub](https://github.com/ruiqi-song/AWAM)
  **Task · Manipulation**

- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34352), Beyond Natural-Language Instructions: Temporal Logic as a Task Language for VLA Models with Visual-Logical Fusion
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34655), Nav4Manip: From Navigation to Dexterous Mobile Manipulation through Co-Evolution, [website](https://nav4manip.github.io/)
  **Task · Loco-Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32241), Motion Chain of Thought: Disentangling Motion Semantics from Visual Appearance for Robotic Manipulation
  **Task · Manipulation**
- 🌟[arXiv 2026.11.24](https://arxiv.org/abs/2611.32081), KeyMemVLA: Subtask-Guided Key Memory for Long-Horizon Robotic Manipulation, [GitHub](https://github.com/Yongwei-Zhang/KeyMemVLA)
  **Task · Manipulation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32016), RoboHarness-RL: Agentic Reinforcement Learning for VLM-Based Robot Manipulation, [website](https://aim-uofa.github.io/RoboHarness-RL/)
  **Task · Manipulation**

- [arXiv 2026.11.23](https://arxiv.org/abs/2611.29947), SAGE-Drive: Benefit-Aware Adaptive Reasoning for Autonomous Driving Planning
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.11.23](https://arxiv.org/abs/2611.31240), Pruning Autonomous Driving VLAs: What to Preserve for Reasoning and Action, [website](https://cvlab-kaist.github.io/MoOP), [GitHub](https://github.com/cvlab-kaist/MoOP)
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31117), Self-Upgrading Embodied Agents
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30997), Generalizing Agentic Robotics via Multi-Teacher On-Policy Distillation
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30516), JEPA-ICL: Progress-Aligned Latent Plans for In-Context Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30145), RMR-VLA: Recurrent Memory Reasoning for Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30389), AgentMoT: An Agentic Mixture-of-Transformers for End-to-End Autonomous Driving
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29813), Hierarchical Reasoning Action Head for Tiny Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.11.22](https://arxiv.org/abs/2611.29339), More Than Picturing the Future: Motion-Oriented Latent Reasoning for Generalizable Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.21](https://arxiv.org/abs/2611.28553), WorldWeave: Rethinking Embodied Navigation through Cross-Task World Modeling
  **Task · Locomotion & Navigation**

- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27915), StereoVLM: Binocular Vision-Language Models for Metric 3D Spatial Reasoning, [website](https://xpeng-robotics.github.io/stereovlm), [GitHub](https://github.com/yanchi-3dv/stereovlm)
  **Task · Manipulation**

- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27219), NavTTT: Adaptive Parametric Memory via Hierarchical Test-Time Training for Vision-and-Language Navigation, [website](https://gamepeopleplay.github.io/NavTTT/), [GitHub](https://github.com/Gamepeopleplay/NavTTT)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26389), ViDecide: Teaching Video Diffusion Models to Reason and Plan Step by Step, [website](https://kevin-thu.github.io/ViDecide)
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26196), EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL
  **Task · Manipulation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25589), GraF-VTA: Neuro-Symbolic Trajectory Generation from Vision and Temporal Logic via Graph-Based Fusion
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25461), ActMem: From Latent Memory Reasoning to Grounded Robotic Action, [GitHub](https://github.com/LigphiDonk/ActMem)
  **Task · Manipulation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24247), Allocentric Memory, Egocentric Acting: A Dual-Frame VLA for Urban Aerial Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24074), SemPhys: Semantic-Physical Co-Learning for Humanoid Motion Generation via Differentiable World Models
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23803), CoT-WAM: Collaborative Training of Vision-Language Models and World-Action Models via Plan Latents
  **Task · Manipulation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22883), Fly as Instructed: Refining World-Action Policies for UAV Vision-Language Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.21258), ThinkWAM: Rethinking Latent Futures for Action Refinement, [website](https://thinkwam-project.github.io/), [GitHub](https://github.com/HaoyunT/Thinkwam)
  **Task · Manipulation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.20767), UNITE: Consolidating Embodied VLM Specialists via Shared-Anchor One-Bit Factorization
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.15](https://arxiv.org/abs/2611.20010), PlanDiv: Test-Time Scaling with Latent Plans for Vision-Language-Action Models
  **Task · Manipulation**
- 🌟[arXiv 2026.11.15](https://arxiv.org/abs/2611.19771), JEPA4R: Embodied JEPA World Models with 4D Point Planning, [website](https://aigeeksgroup.github.io/JEPA4R), [GitHub](https://github.com/AIGeeksGroup/JEPA4R)
  **Task · Manipulation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19287), VLN-Flash: Parallel Action Decoding with Adaptive Execution for Vision-and-Language Navigation
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.11.13](https://arxiv.org/abs/2611.18562), Training Reasoning Models in Simulation to Natively Use Real Robots, [website](https://mit-han-lab.github.io/pear-blog/), [code](https://github.com/mit-han-lab/pear)
  **Task · Manipulation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17442), Racing the Clock: Teaching VLNs Budget-Conditioned Object Search, [GitHub](https://github.com/GoldenGait/racing-the-clock)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17160), XBot-Omni: An Omni-Modal Model for Embodied Understanding and Interaction
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.14840), SPIRE: Task-agnostic embodied continual learning through autonomous situation inference and causal motor-primitive reuse
  **Evaluation**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.14432), One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge, [GitHub](https://github.com/Robot-Learning-Collective/behavior-1k-solution-2026)
  **Task · Loco-Manipulation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12136), LHNav: Long-Horizon Humanoid Navigation via Multirate Coordination and Physics-Grounded Action Data, [website](https://robbyant-research.github.io/LHNav/), [GitHub](https://github.com/robbyant-research/LHNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12087), Compass 1: Towards Open-World and Persistent Embodied Navigation from Monocular RGB Videos, [website](https://www.archon.tech/research/compass1), [GitHub](https://github.com/OpenDriveLab/Compass)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.06](https://arxiv.org/abs/2611.09124), Toward the Era of Agentic Embodied Intelligence, [GitHub](https://github.com/AutoLab-SAI-SJTU/A2MEAS)
  **Task · Manipulation + Loco-Manipulation**
- [arXiv 2026.11.05](https://arxiv.org/abs/2611.08039), HITCH: Teaching a Vision-Language Model to Operate a Humanoid through a Whole-Body Harness, [GitHub](https://github.com/Axellwppr/HITCH)
  **Task · Loco-Manipulation**
- [arXiv 2026.10.30](https://arxiv.org/abs/2610.41216), TinyAstral: Transferring Self-Evolving Harnesses to Tiny Generalist Manipulation Agents, [GitHub](https://github.com/Garfield-kh/TinyAstral)
  **Task · Manipulation**
- [arXiv 2026.10.29](https://arxiv.org/abs/2610.40799), CaPtain: A Pipeline for Post-Training Code-as-Policy Robot Agents, [GitHub](https://github.com/waltstephen/CaPtain)
  **Task · Manipulation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.36013), OmniBrain-0: A Unified Agentic Model for Embodied Intelligence, [GitHub](https://github.com/luo-yc17/OmniBrain-0)
  **Task · Manipulation + Locomotion & Navigation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35817), Pretraining Knows What, Simulation Teaches How: Compositional Generalization for Agentic Robotics
  **Task · Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.30478), Externalise the Memory: A Pre-Registered Study of Where an Embodied Agent's Experience Should Live, [GitHub](https://github.com/TPEmist/AionGenos)
  **Task · Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.30136), Agentic World Action Model, [workshop](https://openreview.net/forum?id=RgpYrdqaFM), [GitHub](https://github.com/ZhuoyangLiu2005/agentic-wam)
  **Task · Manipulation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.29329), Plan First, Act Later: Streaming Reasoning for Executable Memory in Robot Control
  **Task · Manipulation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.28589), AgenticRoboRL: Bringing Coding-Agent Post-Training to Agentic Robotics, [GitHub](https://github.com/xinxinliu-ai/AgenticRoboRL)
  **Task · Manipulation**
- [arXiv 2026.10.19](https://arxiv.org/abs/2610.25785), Long-Horizon Multi-Object Rearrangement via Distilled Tree Search over Continuous Actions, [CoRL 2026](https://openreview.net/forum?id=hWuk4y2AeR), [website](https://distilled-search.github.io), [GitHub](https://github.com/kallol-saha/DISCO)
  **Task · Manipulation**
- [arXiv 2026.10.16](https://arxiv.org/abs/2610.23334), LAW: Unifying Language, Action, and World Modeling for Agentic Physical Intelligence, [GitHub](https://github.com/hey-cjj/LAW)
  **Task · Manipulation**
- [arXiv 2026.10.16](https://arxiv.org/abs/2610.23018), VLA-Fabric: Learning Interaction for Composable Multi-Arm VLA Agents, [GitHub](https://github.com/NEBULIS-Lab/VLA-Fabric)
  **Task · Manipulation**
- [arXiv 2026.10.11](https://arxiv.org/abs/2610.15572), Look Before You Move: Agent-Interface-Aligned Supervision for Open-World Mobile Manipulation, [GitHub](https://github.com/ConnerQiu/look-before-you-move)
  **Task · Loco-Manipulation + Locomotion & Navigation**
- [arXiv 2026.10.10](https://arxiv.org/abs/2610.14601), StateSkill-Agent: An Effective and Efficient Embodied Agent via State-conditioned Skill
  **Task · Manipulation**
- [arXiv 2026.09.27](https://arxiv.org/abs/2609.33378), Recursive Harness Distillation across Agents for Robot Manipulation
  **Task · Manipulation**
- [arXiv 2026.09.26](https://arxiv.org/abs/2609.32416), RE-0: Verified Recursive Improvement of Embodied Code-as-Policy Agents through Local On-Policy Distillation
  **Task · Manipulation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.28429), Watch, Recall, Act: Always-On Robots in Concurrent Embodied Streams
  **Evaluation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.28256), MemBodied: Recurrent Associative Memory for Vision-Language-Action Models, [workshop](https://openreview.net/forum?id=ttNVX8zEcB), [GitHub](https://github.com/declare-lab/MemBodied)
  **Task · Manipulation**
- [arXiv 2026.09.20](https://arxiv.org/abs/2609.23578), AR-WAM: A Visual-Conditioned Agent-Ready World Action Model for Robotic Manipulation, [GitHub](https://github.com/AR-WAM/AR-WAM)
  **Task · Manipulation**
- [arXiv 2026.09.19](https://arxiv.org/abs/2609.22895), H-VLA: Hierarchical Vision-Language-Action Model with Key-Action Reasoning and Motion Planning in a Unified Action Space, [CoRL 2026](https://openreview.net/forum?id=ST0jumL7Ma)
  **Task · Manipulation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.20820), Workspace Models: Lightweight Robotic Memory via Saliency-Driven Supervision, [CoRL 2026](https://openreview.net/forum?id=aPosmVaV9y)
  **Task · Manipulation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.18669), M³P-R1: Reinforcement Learning for Large Language Model Guided Multi-Modal Motion Planning via MIP Code Generation, [CoRL 2026](https://openreview.net/forum?id=GFxjqZVSND), [GitHub](https://github.com/XingpengSun0/CoRL-26-M3P-R1)
  **Evaluation**
- [arXiv 2026.09.10](https://arxiv.org/abs/2609.11561), Memory as Plans: World-Action Modeling with Memory-Grounded Planning, [GitHub](https://github.com/aipixel/MaP-WAM)
  **Task · Manipulation**
- [arXiv 2026.08.26](https://arxiv.org/abs/2608.26053), R³: Training Robots to Reason in Natural Language via Reinforcement Learning, [CoRL 2026](https://openreview.net/forum?id=9I9DPyr2f9), [website](https://robotic-reasoner.github.io/), [GitHub](https://github.com/robotic-reasoner/robotic-reasoner.github.io)
  **Task · Manipulation**
- [arXiv 2026.08.20](https://arxiv.org/abs/2608.19729), SafeBranch: Branch-Pair Safety Alignment for Embodied Agents, [GitHub](https://github.com/98hyunse/SafeBranch)
  **Evaluation**
- [arXiv 2026.08.14](https://arxiv.org/abs/2608.14047), Evolve Vision-Language-Action Model into an Agent with On-the-fly Tool-use
  **Task · Manipulation**
- [arXiv 2026.08.06](https://arxiv.org/abs/2608.05999), Beyond Flat Policies: Hierarchical Post-Training for Embodied Agents in Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.07.20](https://arxiv.org/abs/2607.18231), FM-VLA: Force-based Memory for Vision-Language-Action Models in Contact-Rich Manipulation, [CoRL 2026](https://openreview.net/forum?id=42z4ov9nRQ), [website](https://qft-333.github.io/FM-VLA-Page/), [GitHub](https://github.com/qft-333/FM-VLA)
  **Task · Manipulation**
- [arXiv 2026.07.20](https://arxiv.org/abs/2607.18016), Closing the Loop in Humanoid VLA: Persistent 3D Object Tokens for Verifiable Loco-Manipulation, [CoRL 2026](https://openreview.net/forum?id=e9OQ6xsma9)
  **Task · Loco-Manipulation**
- [arXiv 2026.07.08](https://arxiv.org/abs/2607.06882), GemNav: Discrete-Token Visual Robot Navigation using a Multimodal Large Language Model, [GitHub](https://github.com/csiro-robotics/GemNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.07](https://arxiv.org/abs/2607.06678), NativeMEM: Native Memory Compression for Long-Horizon Robotic Manipulation, [CoRL 2026](https://openreview.net/forum?id=hJv9yhbgxR), [website](https://opendrivelab.com/NativeMEM), [GitHub](https://github.com/OpenDriveLab/NativeMEM)
  **Task · Manipulation**
- [arXiv 2026.07.05](https://arxiv.org/abs/2607.04426), ACE-Brain-0.5: A Unified Embodied Foundational Model for Physical Agentic AI, [GitHub](https://github.com/DAXIAORobotics/ACE-Brain-0.5)
  **Evaluation**
- [arXiv 2026.06.26](https://arxiv.org/abs/2606.27871), LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation
  **Task · Locomotion & Navigation**
- 🌟[arXiv 2026.06.18](https://arxiv.org/abs/2606.20092), EventVLA: Event-Driven Visual Evidence Memory for Long-Horizon Vision-Language-Action Policies, [CoRL 2026](https://openreview.net/forum?id=8FGH4qAdNB), [code](https://github.com/InternRobotics/EventVLA)
  **Task · Manipulation**
- [arXiv 2026.06.16](https://arxiv.org/abs/2606.18363), Guava: Distilling Frontier VLMs into a Compact Agent through a Robotic Manipulation Harness, [workshop](https://openreview.net/forum?id=02FSMHg6ii), [GitHub](https://github.com/hdacnw/guava-release)
  **Task · Manipulation**
- [arXiv 2026.06.16](https://arxiv.org/abs/2606.18112), Qwen-RobotNav Technical Report: A Scalable Navigation Model Designed for an Agentic Navigation System, [GitHub](https://github.com/QwenLM/Qwen-RobotNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.16](https://arxiv.org/abs/2606.17937), ThinkingVLA: Interleaved Vision and Language Reasoning for Robotic Manipulation, [CoRL 2026](https://openreview.net/forum?id=fGWkovHMQE), [GitHub](https://github.com/Fitz135/thinkingvla)
  **Task · Manipulation**
- [arXiv 2026.06.13](https://arxiv.org/abs/2606.20679), MemoryVAM: Integrating Memory into Video Action Model for Robot Manipulation, [CoRL 2026](https://openreview.net/forum?id=aITDcHSCTW), [website](https://MemoryVAM.github.io/), [GitHub](https://github.com/memoryvam/memoryvam.github.io)
  **Task · Manipulation**
- [arXiv 2026.06.12](https://arxiv.org/abs/2606.14551), TRACE: Trajectory-Routed Causal Memory for Delayed-Evidence Visuomotor Imitation, [CoRL 2026](https://openreview.net/forum?id=aPppmSJzb5), [website](https://jeong-zju.github.io/trace), [GitHub](https://github.com/Jeong-zju/corl-trace)
  **Task · Manipulation**
- [arXiv 2026.06.06](https://arxiv.org/abs/2606.08029), IntentNav: Learning Spatial-Visual Object Navigation from Human Demonstrations, [CoRL 2026](https://openreview.net/forum?id=6RJsxVCnhB), [website](https://wmn7.github.io/IntentNav/), [GitHub](https://github.com/wmn7/IntentNav)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.05](https://arxiv.org/abs/2606.07107), Coarse-to-Control: Action-Token Planning for Vision-Language-Action Models, [CoRL 2026](https://openreview.net/forum?id=tegLlXBRCU)
  **Task · Manipulation**
- 🌟[arXiv 2026.06.04](https://arxiv.org/abs/2606.05979), World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis, [CoRL 2026](https://openreview.net/forum?id=OIhLrULoIq), [code](https://github.com/SJTU-DENG-Lab/WLA)
  **Task · Manipulation**
- [arXiv 2026.05.13](https://arxiv.org/abs/2605.13119), Towards Long-horizon Embodied Agents with Tool-Aligned Vision-Language-Action Models
  **Task · Manipulation**
- [arXiv 2026.05.04](https://arxiv.org/abs/2605.02881), MolmoAct2: Action Reasoning Models for Real-world Deployment, [CoRL 2026](https://openreview.net/forum?id=Q6xWLHyg6x), [website](https://allenai.org/blog/molmoact2), [GitHub](https://github.com/allenai/molmoact2)
  **Task · Manipulation**
- 🌟[arXiv 2026.04.30](https://arxiv.org/abs/2604.27472), PRTS: A Primitive Reasoning and Tasking System via Contrastive Representations, [CoRL 2026](https://openreview.net/forum?id=QwpnI3BlwT), [code](https://github.com/TeleHuman/PRTS)
  **Task · Manipulation**
- [arXiv 2026.04.24](https://arxiv.org/abs/2604.22615), GazeVLA: Learning Human Intention for Robotic Manipulation, [CoRL 2026](https://openreview.net/forum?id=l0bwpzWRKy), [website](https://gazevla.github.io), [GitHub](https://github.com/lichy2004/GazeVLA)
  **Task · Manipulation + Interaction & Collaboration**
- [arXiv 2026.04.23](https://arxiv.org/abs/2604.21924), Long-Horizon Manipulation via Trace-Conditioned VLA Planning, [CoRL 2026](https://openreview.net/forum?id=n31eEof0k3), [website](https://www.liuisabella.com/LoHoManip)
  **Task · Manipulation**
- [arXiv 2026.04.21](https://arxiv.org/abs/2604.18933), Gated Memory Policy: In-Context Memorization and Adaptation, [CoRL 2026](https://openreview.net/forum?id=TZM6J864Lf), [website](https://gated-memory-policy.github.io), [GitHub](https://github.com/real-stanford/gated-memory-policy)
  **Task · Manipulation**
- [arXiv 2026.04.10](https://arxiv.org/abs/2604.08983), AssemLM: A Spatial Reasoning Multimodal Large Language Model for Robotic Assembly, [GitHub](https://github.com/TeleHuman/AssemLM)
  **Task · Manipulation**
- [arXiv 2026.04.01](https://arxiv.org/abs/2604.01213), Collaborative Task and Path Planning for Heterogeneous Robotic Teams using Multi-Agent PPO, [GitHub](https://github.com/leggedrobotics/multi_robot_global_planner)
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.25](https://arxiv.org/abs/2603.24576), Chameleon: Control-Indexed Prospective Memory for Visuomotor Manipulation, [GitHub](https://github.com/gxyes/MARS_Chameleon)
  **Task · Manipulation**
- [arXiv 2026.03.06](https://arxiv.org/abs/2603.06084), Multimodal Behavior Tree Generation: A Small Vision-Language Model for Robot Task Planning, [GitHub](https://github.com/AIRLab-POLIMI/multimodal-BT)
  **Evaluation**
- [arXiv 2026.03.04](https://arxiv.org/abs/2603.03596), MEM: Multi-Scale Embodied Memory for Vision Language Action Models, [CoRL 2026](https://openreview.net/forum?id=5TiiTY1fK3), [website](https://pi.website/research/memory)
  **Task · Manipulation**
- [arXiv 2026.02.27](https://arxiv.org/abs/2602.24235), SafeGen-LLM: Enhancing Safety Generalization in Task Planning for Robotic Systems
  **Evaluation**
- [arXiv 2026.02.04](https://arxiv.org/abs/2602.04515), EgoActor: Grounding Task Planning into Spatial-aware Egocentric Actions for Humanoid Robots via Visual-Language Models
  **Task · Loco-Manipulation**
- [arXiv 2026.01.05](https://arxiv.org/abs/2601.02295), CycleVLA: Proactive Self-Correcting Vision-Language-Action Models via Subtask Backtracking and Minimum Bayes Risk Decoding, [GitHub](https://github.com/dannymcy/cyclevla_code)
  **Task · Manipulation**
- [arXiv 2025.11.27](https://arxiv.org/abs/2511.22134), DualVLA: Building a Generalizable Embodied Agent via Partial Decoupling of Reasoning and Action, [GitHub](https://github.com/CostaliyA/DualVLA)
  **Task · Manipulation**

## Related evaluations and resources

These works evaluate capabilities across architectures or study components such as perception, simulators, robot design and safety.

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.51061), Evolving Physics Simulators via Next-Frame Prediction with Agent Swarms, [website](https://www.cs.toronto.edu/~lunjun/evolving-physics-simulators)
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.51095), Generalization Under Imperfect Geometry: An Empirical Study of LLM-Based Robot Coding Agents
  **Evaluation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.51037), Where Do World Action Models Read Language? Instructions Reach the Action Through Video Tokens
  **Evaluation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50975), Physical RSI Gym: An Evaluation Framework for Physical Recursive-Self-Improvement
  **Evaluation**

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.50937), Reversed Action Effects in Driving World Models, [website](https://jewelben.vercel.app/reversed-action-effects), [GitHub](https://github.com/jewelben/reversed-action-effects)
  **Evaluation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50651), RoboMME-Tempo: Benchmarking and Mitigating Temporal Shortcuts in Robotic Memory
  **Evaluation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.50307), Robometrics: Benchmarking Human Capabilities for Generalist Humanoid Robots
  **Evaluation**

- 🌟[arXiv 2026.12.31](https://arxiv.org/abs/2612.49881), Who Gets to Interrupt? A Measured-Latency Diagnostic Study of Simulated Audio-Visual Manipulation, [GitHub](https://github.com/fanshengzhe97/midmotion)
  **Task · Manipulation + Interaction & Collaboration**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49708), RoGE: Benchmarking Robot Adaptation in a Changing World
  **Evaluation**

- [arXiv 2026.12.31](https://arxiv.org/abs/2612.49636), FR-Score: The Context-Dependent Decision Value of Prediction-Error Interactions in Visual World-Model Planning
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48815), Dual-Sim: Interlocked Physical-Generative World Simulator for Robotic Manipulation, [website](https://dual-sim-project.github.io), [GitHub](https://github.com/chengaopro/Dual-Sim)
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48327), Interject: Measuring the Value of Interrupting a Robot Policy, [website](https://modaxiansheng.github.io/Interject-Project), [GitHub](https://github.com/modaxiansheng/Interject)
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48092), ThinkTime-Bench: How Fast Must a Robot Think?, [website](https://vincent-leon.github.io/ThinkTime-Bench/), [GitHub](https://github.com/Vincent-Leon/ThinkTime-Bench)
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.47970), RoboMurphy: Benchmarking Closed-Loop Recovery of Robot-Use Agents under Chained Physical Traps, [website](https://fudancvl.github.io/robotics/robomurphy/), [GitHub](https://github.com/FudanCVL/RoboMurphy)
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.48206), VisuoSelf: Embodied Self-Recognition via Visuomotor Contingencies, [website](https://imagineerfeng.github.io/VisuoSelfPage), [GitHub](https://github.com/ImagineerFeng/VisuoSelf)
  **Evaluation**

- 🌟[arXiv 2026.12.30](https://arxiv.org/abs/2612.47757), AirDive: Selective Corrections for Frozen Robot Policies, [website](https://modaxiansheng.github.io/AirDive), [GitHub](https://github.com/modaxiansheng/AirDive)
  **Evaluation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.49213), Can an Embodied Agent Act Now? AuthActBench: A Diagnostic Benchmark for Authorization-Aware Action under Visual Uncertainty
  **Evaluation**

- [arXiv 2026.12.30](https://arxiv.org/abs/2612.48217), Adversarially Robust Failure Monitoring for Vision--Language--Action Policies
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.45801), When Must a Robot Plan Change? Safety Judgements and Action Changes in Language Models
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.45889), RobotEQ 4.0: Towards Counterfactual Social Proactive Intelligence in Embodied Agents
  **Evaluation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.45978), Auditing world models with limited controller access, [GitHub](https://github.com/ay-bh/world-model-audit)
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46049), HomeHazard3D: Benchmarking Robot Safety and Reliabilityin Reconstructed 3D Household Scenes
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46056), Can Embodied Agents Proactively Take Socially Appropriate Actions?, [website](https://yutoshibata07.github.io/EmbSocialBench)
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.46224), BAAI REAL: A Unified Evaluation Framework for Physical AI in Real-World Applications
  **Evaluation**

- 🌟[arXiv 2026.12.29](https://arxiv.org/abs/2612.47170), Selection Regret: Validating Automatic Evaluators for Robot Policies, [GitHub](https://github.com/dongdongbh/selection-regret)
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.47436), Do Successful World Model Rollouts Survive Action Replay? A Paired Analysis of Vision-Language-Action Policies in LIBERO
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.47408), Outcome Testing and Grounding for Action-Conditioned Video World Models
  **Evaluation**

- [arXiv 2026.12.29](https://arxiv.org/abs/2612.47401), A Systematic Study of Long-Context Streaming Audiovisual Memory Representations for Embodied Agents
  **Evaluation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45578), MapNavBench: Diagnosing Navigation with Vision-Language Models under Map-to-World Gaps, [website](https://muxin-zhou.github.io/MapNavBench), [GitHub](https://github.com/muxin-zhou/MapNavBench)
  **Evaluation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44088), BEHAVIOR Humanoid: A Large-scale Loco-manipulation Simulation Benchmark for Whole-body Intelligence, [website](http://behavior-humanoid.stanford.edu)
  **Task · Loco-Manipulation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44233), Harnessing General Foundation Models as World Models
  **Evaluation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44553), Do We Still Need Grasp Detectors? Investigating the Capabilities and Expert Overreliance of Multimodal Foundation Models
  **Evaluation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.44596), RoboNCAP: Would Your Robot Brake for a Hand? Contact, Recovery and Indirect Risk in Robot Manipulation, [website](https://blog.yanghai.xyz/RoboNCAP-Project), [GitHub](https://github.com/coco401/RoboNCAP)
  **Evaluation**

- [arXiv 2026.12.28](https://arxiv.org/abs/2612.44887), Safety Doesn't Translate: Cross-Lingual Safety Degradation in VLM-Controlled Robots
  **Evaluation**

- 🌟[arXiv 2026.12.28](https://arxiv.org/abs/2612.45193), ORA: A Controlled Study of Scaffolding and Action Abstraction for Open Robot-Use Agents, [website](https://fastrua.ai/ora), [GitHub](https://github.com/fast-rua/ORA)
  **Evaluation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43446), Which Object Comes First? How Vision-Language Models Follow Action Order in Robot Instructions
  **Evaluation**

- 🌟[arXiv 2026.12.27](https://arxiv.org/abs/2612.43528), The Same Action in Every Country: Measuring Cultural Etiquette in Language Model Planners for Humanoid Robots, [GitHub](https://github.com/seochan99/RobotEtiquette)
  **Evaluation**

- [arXiv 2026.12.27](https://arxiv.org/abs/2612.43849), REGAIN: Understanding Failure Handling in Robot Foundation Models, [website](https://regain-robotics.github.io/)
  **Evaluation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42551), Masonry Dojo: Evaluating General-Purpose Large Language Models as Robot Policies for Precision Tasks in Construction
  **Evaluation**

- 🌟[arXiv 2026.12.26](https://arxiv.org/abs/2612.42714), When Can Local Planning Replace Search in World Models?, [GitHub](https://github.com/ashesh8500/local-planning-world-models)
  **Evaluation**

- [arXiv 2026.12.26](https://arxiv.org/abs/2612.42983), Do Embodied In-Context Learners Infer Physics from Demonstrations?
  **Evaluation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41623), 3DProgramWorld: Learning Programmatic World Models for Dense 3D Dynamics
  **Task · Manipulation**

- [arXiv 2026.12.25](https://arxiv.org/abs/2612.41875), JoyBench 1.0: A Benchmark and Paired Egocentric Dataset for Long-Horizon Robotic Manipulation
  **Task · Manipulation + Loco-Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40699), LitchiCore: A Task-Oriented Physics Engine for Real-to-Sim-to-Real Robot Learning, [GitHub](https://github.com/Litchi-AI/LitchiCore)
  **Evaluation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41209), AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation, [website](https://engineai-robotics.github.io/Awaken)
  **Task · Loco-Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41454), WAM Beats VLA on Most Tasks in a Controlled Comparison, [GitHub](https://github.com/iPPLab/WAM-vs-VLA)
  **Task · Manipulation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41273), Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections
  **Evaluation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.40144), Mobility General Intelligence: A Conceptual Exploration, [website](https://michigan-traffic-lab.github.io/mgi_testing/)
  **Evaluation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40507), SkydivetoLab: From Screen Actions to Robot Motion and Scientific Measurements, [website](https://haochengwang23.github.io/SkydivetoLab/), [GitHub](https://github.com/SII-ESILab/SkydivetoLab)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40532), WEDex: Can Frontier Models Control Two Dexterous Hands in the Real World?, [website](https://worldengine.ai/wedex/), [GitHub](https://github.com/worldEngineDev/WEDex-Harness)
  **Task · Manipulation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.40954), From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf, [website](https://wan-research-group.github.io/EmbodiedPerf/), [GitHub](https://github.com/wan-research-group/EmbodiedPerf)
  **Evaluation**

- 🌟[arXiv 2026.12.24](https://arxiv.org/abs/2612.41439), Seasoned Place: Benchmarking Spatial Understanding for Seasoned Robots, [website](https://seasoned-place.github.io/), [GitHub](https://github.com/JeonghwaHeo/seasoned-place)
  **Evaluation**

- [arXiv 2026.12.24](https://arxiv.org/abs/2612.41457), Rethinking Scene Graphs in the Foundation Model Era: From Visual Relations to World-State Abstractions, [website](https://scene-graph.github.io/survey/), [GitHub](https://github.com/scene-graph/Awesome-Scene-Graph-Generation)
  **Survey scope**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38133), ResetGuard: Preparing Context Resets Ahead of Demand in On-Device Streaming Vision-Language Navigation
  **Task · Locomotion & Navigation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.38303), DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success, [GitHub](https://github.com/linkerbot-org/DexGauge)
  **Evaluation**

- 🌟[arXiv 2026.12.23](https://arxiv.org/abs/2612.39846), Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space, [website](https://ganwanshui.github.io/Spatial-Coding-First-Exam/), [GitHub](https://github.com/GANWANSHUI/Spatial-Coding-First-Exam)
  **Evaluation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38776), IFRoboEval: Compositional Evaluation of Fine-Grained Instruction Following in Robotic Manipulation
  **Evaluation**

- [arXiv 2026.12.23](https://arxiv.org/abs/2612.38163), Litchi: A Multiscale Agentic Simulator for Physical AI
  **Evaluation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.36281), 4DTac: Imagining Touch from Visual Geometry for Contact-Rich Manipulation, [website](https://haoming99.github.io/4DTac), [GitHub](https://github.com/Haoming99/4DTac)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36361), Raiden: Multi-Modal Data Collection and Digital-Twin Policy Evaluation for Bimanual YAMs, [website](https://raiden.tri.global)
  **Task · Manipulation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.38064), maPO-Exec: An Execution Ontology for Efficient Multi-Agent Plan Execution and Fault Diagnosis
  **Evaluation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36406), RoamBench: What's Next for VLMs in General Mobility Beyond Arrival?, [GitHub](https://github.com/ZYT-AIM/ZYT-RoamBench)
  **Evaluation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36576), CoMeBench: A Contract-Structured Benchmark for Memory-Dependent Humanoid Loco-Manipulation
  **Evaluation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.36861), ReCASE: Cross-Embodiment Evaluation of Robot Execution Quality
  **Evaluation**

- 🌟[arXiv 2026.12.22](https://arxiv.org/abs/2612.37516), RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents, [website](https://xwzhang221.github.io/RUA-Arena/), [GitHub](https://github.com/xwzhang221/RUA-Arena)
  **Evaluation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37522), Whole-Body Coordination in Mobile Manipulation: When, How, and to What End?
  **Survey scope**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37604), Body-of-Thought: Benchmarking Agentic Programming with Whole-body Physical Reasoning
  **Evaluation**

- [arXiv 2026.12.22](https://arxiv.org/abs/2612.37619), RAP: Resolution-Aware World-Model Planning via Error-Guided Early Stopping
  **Evaluation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34715), Do World Models Help Vision Language Models Anticipate Driving Risks
  **Evaluation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.34004), EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works, [website](https://meituan-longcat.github.io/EmbodiGrade/), [GitHub](https://github.com/meituan-longcat/EmbodiGrade)
  **Evaluation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.35038), Measuring progress in embodied AI for autonomous scientific experimentation, [website](https://csu-jpg.github.io/LabAtlas.github.io/), [GitHub](https://github.com/CSU-JPG/LabAtlas)
  **Evaluation**

- 🌟[arXiv 2026.12.21](https://arxiv.org/abs/2612.35352), RoboVIF: Do Robots Follow What They Are Shown?, [website](https://robovif.github.io/), [GitHub](https://github.com/robovif/robovif)
  **Task · Manipulation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.33998), Where Thought Meets the World: Anatomy of Embodied Agent Harnesses
  **Survey scope**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.34431), Unisis: AI Agent for Embodied Intelligence that Enables Simulation, Rendering, Synthesis, Learning, Validation, and Deployment
  **Evaluation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35217), Embodied Agents of Chaos: Characterizing Interaction Vulnerabilities in Foundation-Model-Driven Robots through Situated Red Teaming, HRI 2027
  **Evaluation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35259), RoboNemesis: Active Testing of Agentic Robotics, [website](https://research.nvidia.com/labs/agentic-robot-intelligence-lab/projects/robneme/)
  **Evaluation**

- [arXiv 2026.12.21](https://arxiv.org/abs/2612.35350), Project MoMaInf: Towards Scaling and Standardizing Sandbox Infrastructure for Embodied Agents
  **Evaluation**

- 🌟[arXiv 2026.12.20](https://arxiv.org/abs/2612.33436), Demo2Eval: From a Single Demonstration to Faithful Real-World Robot Policy Evaluation, [website](https://sii-liulab.github.io/Demo2Eval/), [GitHub](https://github.com/SII-LiuLab/Demo2Eval)
  **Evaluation**

- 🌟[arXiv 2026.12.20](https://arxiv.org/abs/2612.33569), Embodied Studio: Benchmarking Robot-Use Agents with Agent-Driven Task Generation, [website](https://ys-imtech.github.io/projects/EmbodiedStudio/), [GitHub](https://github.com/YS-IMTech/EmbodiedStudio)
  **Evaluation**

- [arXiv 2026.12.19](https://arxiv.org/abs/2612.32182), Hidden Solver Dependencies in LLM-Generated Manipulation Controllers
  **Evaluation**

- 🌟[arXiv 2026.12.18](https://arxiv.org/abs/2612.30012), Beyond Scene Geometry: Benchmarking and Enhancing Embodied Metric Reasoning, [GitHub](https://github.com/liuli350/AgentRel3D)
  **Evaluation**

- [arXiv 2026.12.18](https://arxiv.org/abs/2612.29963), Hidden in Plain Pieces: Jailbreaking LVLM-based Embodied Agents via Compositional Environment Injection, [GitHub](https://github.com/Daisy-Zhang/CoEnv)
  **Evaluation**

- [arXiv 2026.12.17](https://arxiv.org/abs/2612.28817), ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments, [website](https://www.cardinal-agi.com/benchmark/arc-agi-3d)
  **Evaluation**

- [arXiv 2026.12.16](https://arxiv.org/abs/2612.25837), Benchmarking and Advancing Physical Reasoning in Large Language Models Through Agents
  **Evaluation**

- 🌟[arXiv 2026.12.16](https://arxiv.org/abs/2612.27404), COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks, [website](https://worv-ai.github.io/COOK-E/), [GitHub](https://github.com/worv-ai/COOK-E)
  **Evaluation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24283), Orderbench: A Unified Benchmark for Temporal and Causal Reasoning Across Multimodal, World-Model, and Embodied AI Systems
  **Evaluation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24717), How Do Large Language and Vision-Language Models Pack a Box? Evaluating AI Models for Grocery Packing Sequences
  **Evaluation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.25045), NavMoments: Benchmarking Open-World Navigation Reasoning in Vision-Language Models, [website](https://navmoments.github.io/), [GitHub](https://github.com/navmoments/navmoments.github.io)
  **Evaluation**

- 🌟[arXiv 2026.12.15](https://arxiv.org/abs/2612.25287), RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents, [website](https://ruabench.github.io/), [GitHub](https://github.com/RLinf/RUABench), [X · author: real-time inference narrows offline model gains](https://x.com/ChaoYuTHU/status/2135358302796325257) (24 likes · 1,762 views · Dec 27, 2026)
  **Evaluation**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.24999), Hierarchical Policy Learning for Dexterous Manipulation: Status and Future, [website](https://sage-physicalai.github.io/dexmanip_survey.github.io/)
  **Survey scope**

- [arXiv 2026.12.15](https://arxiv.org/abs/2612.25122), RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents, [website](https://scalelab-evolve.github.io/roborsibench.github.io/)
  **Evaluation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.22690), MARCS: Multi-Agent Reasoning for CARLA Simulations of Autonomous Driving from the Waymo Open Motion Dataset
  **Evaluation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.23203), CapabilityBench: A Persistent-Life Benchmark for Embodied Agent Capabilities
  **Evaluation**

- [arXiv 2026.12.14](https://arxiv.org/abs/2612.21549), A Controlled Evaluation of Memory Architectures for Embodied Long-Horizon Planning
  **Evaluation**

- 🌟[arXiv 2026.12.14](https://arxiv.org/abs/2612.22083), Can an Optimizer Agent Replace a Learning-Rate Sweep? A Diagnostic Study of Agent-in-the-Loop Optimization for VLA Post-Training, [GitHub](https://github.com/lzrbit/opal-vla-study)
  **Evaluation**

- [arXiv 2026.12.13](https://arxiv.org/abs/2612.21056), CoReGen: Coupled Planning and Hierarchical Revision for Physically Interactive Building-Scale Scene Generation
  **Evaluation**

- [arXiv 2026.12.13](https://arxiv.org/abs/2612.21012), Agentic Real-to-Sim Mapping for Robot Localisation
  **Evaluation**

- [arXiv 2026.12.13](https://arxiv.org/abs/2612.20635), ArtiLogic: Manual-Grounded Generation of 3D Appliances with Physically Executable Logic, [website](https://jz-wu.github.io/artilogic/), [GitHub](https://github.com/JZ-Wu/ArtiLogic)
  **Evaluation**

- [arXiv 2026.12.12](https://arxiv.org/abs/2612.19531), Tabletop Benchmarks Hide the Gap: Evaluating Frontier LLMs on Real Humanoids and Dexterous Hands, [website](https://current-robotics.com/currentdojo)
  **Evaluation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.19403), CoEgoGuide: Learning Handler-Aware Navigation for Robot Guide Dogs from Paired Robot and Human Egocentric Views, [GitHub](https://github.com/RuipingL/CoEgoGuide)
  **Evaluation**

- [arXiv 2026.12.11](https://arxiv.org/abs/2612.18240), One More Look and It'll Explode: LLM-Controlled Robots Lose Reachable Goals Before They Look Again
  **Evaluation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.17223), The Vase Test: When Honest Work Fails the Check in Robot-Use Agents, [GitHub](https://github.com/freddefokue/vase-test)
  **Evaluation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.17071), DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation, [GitHub](https://github.com/young-tianyi/driveverse)
  **Evaluation**

- 🌟[arXiv 2026.12.10](https://arxiv.org/abs/2612.17522), What Does GPT-6-Astra Score When Nothing Is Tailored to a Benchmark?, [website](https://starvla.github.io/blogs/starRoboEval/), [GitHub](https://github.com/starVLA/starRoboEval)
  **Evaluation**

- [arXiv 2026.12.10](https://arxiv.org/abs/2612.16633), PhAIL: Real-Robot Policy Benchmarking from First Principles, [website](https://phail.ai)
  **Evaluation**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.15479), RobotArena∞ 360: Open-World Robot Evaluation with Simulation-Native Agentic Scoring, [website](https://robotarena360.github.io/)
  **Evaluation**

- 🌟[arXiv 2026.12.09](https://arxiv.org/abs/2612.15352), Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work, [website](http://www.robot-daily-exam.com), [GitHub](https://github.com/tapeo-ai/robot-daily-exam)
  **Evaluation**

- [Science Robotics 2026.12.09](https://www.science.org/doi/10.1126/scirobotics.aej9312), Robot learning: From the decade of action to the decade of interaction
  **Survey scope**

- [arXiv 2026.12.09](https://arxiv.org/abs/2612.15228), RoboExam: A Shared-Task Benchmark for Robotic Components and Systems, [GitHub](https://github.com/roboexam/roboexam.github.io)
  **Evaluation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13060), Grounded, Automated, and Explainable: A Neurosymbolic Framework for Robot Affordance Reasoning
  **Evaluation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.13899), CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs
  **Evaluation**

- [arXiv 2026.12.08](https://arxiv.org/abs/2612.12375), ProxyPilot: Render-Aware Physical Adversarial Patches for Robot Policies
  **Evaluation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10698), TutelaBench: Evaluating the Safety of LLM Planners for Care Robots Among Simulated Humans
  **Evaluation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.11498), Humanoid World: A Comprehensive Benchmark for Humanoid Loco-Manipulation from Simulation to the Real World, [website](https://humanoidworld.github.io/)
  **Evaluation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.12064), RoboCommons: Open, Evolving Evaluation for Generalist Robot Policies, [website](https://robo-commons.github.io/)
  **Evaluation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.11989), HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks
  **Evaluation**

- [arXiv 2026.12.07](https://arxiv.org/abs/2612.10561), RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks
  **Evaluation**

- 🌟[arXiv 2026.12.07](https://arxiv.org/abs/2612.10501), e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents, [website](https://bbbbhua1.github.io/e2RUA-page/), [GitHub](https://github.com/roboquiz/roboquiz)
  **Evaluation**

- [arXiv 2026.12.06](https://arxiv.org/abs/2612.09300), Battle Robots: Evaluating Agents through Robot Design and Simulated Combat
  **Evaluation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.07823), Harnessing MLLMs through Stateful Active Perception for 3D Fine-Grained Embodied Reasoning, AAAI 2027
  **Evaluation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.08379), What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents
  **Evaluation**

- 🌟[arXiv 2026.12.04](https://arxiv.org/abs/2612.08233), Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks, [website](https://shard-jailbreak.github.io/), [GitHub](https://github.com/sunggunlee/shard)
  **Evaluation**

- [arXiv 2026.12.04](https://arxiv.org/abs/2612.06775), Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show
  **Survey scope**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05648), Evidence-Grounded Trajectory Diagnosis for Robot Harness Improvement
  **Evaluation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.05836), Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures, [GitHub](https://github.com/Gariscat/beyond-motion-execution)
  **Evaluation**

- [arXiv 2026.12.03](https://arxiv.org/abs/2612.06301), Agentic Policies: A Tutorial, [website](https://agenticpolicies.org)
  **Survey scope**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.03110), InterTrojan: Interaction-Aware Backdoor Attacks on Multi-Agent Vision-Language-Action Systems
  **Evaluation**

- 🌟[arXiv 2026.12.02](https://arxiv.org/abs/2612.03204), Measuring Agentic Physical Reasoning, [GitHub](https://github.com/Kyunnilee/apro)
  **Evaluation**

- [arXiv 2026.12.02](https://arxiv.org/abs/2612.03452), Robot Control Does Not Make Agents More Robust to Visual Attacks
  **Evaluation**

- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.01475), PersonaRobotBench: A Benchmark for User-Preference Inference and Personalized Robot Execution, [website](https://matraix-ai.github.io/PersonaRobotBench-website/), [GitHub](https://github.com/MatrAIx-ai/PersonaRobotBench-release)
  **Task · Interaction & Collaboration**

- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.00957), RoboSimReady: Can Coding Agents Construct Simulation from Real Observation for Robot Interaction?, [website](https://robosimready.github.io/), [GitHub](https://github.com/RoboSimReady/code)
  **Evaluation**
- 🌟[arXiv 2026.12.01](https://arxiv.org/abs/2612.02012), RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents, [website](https://fudancvl.github.io/robotics/roboescape/), [GitHub](https://github.com/FudanCVL/roboescape)
  **Task · Loco-Manipulation**
- [arXiv 2026.12.01](https://arxiv.org/abs/2612.02878), Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation, [website](https://tum-avs.github.io/Loop2Scenic/), [GitHub](https://github.com/TUM-AVS/Loop2Scenic)
  **Evaluation**

- [arXiv 2026.12.01](https://arxiv.org/abs/2612.01746), Agentic AI for Long-Horizon Robotic Tasks: A Qualitative Comparison of Design Approaches
  **Survey scope**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40911), RetrACER: Multi-Session Navigation Memory for Efficient Lifelong Spatio-Temporal Reasoning
  **Evaluation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41423), MURIS: A Map-Centric Multimodal Model and Benchmark for Indoor Spatial Reasoning
  **Evaluation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.41757), WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation, [website](https://alibaba-damo-academy.github.io/WorldOlympiad/), [GitHub](https://github.com/alibaba-damo-academy/WorldOlympiad)
  **Evaluation**
- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.40798), AgentAssemble: Self-Improving Agents for Articulated 3D Asset Assembly, [website](https://alaya-lab.github.io/AgentAssemble/), [GitHub](https://github.com/AlayaLab/AgentAssemble)
  **Evaluation**

- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.40749), Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models, [website](https://aigeeksgroup.github.io/Code2RSI), [GitHub](https://github.com/AIGeeksGroup/Code2RSI)
  **Evaluation**

- [arXiv 2026.11.30](https://arxiv.org/abs/2611.40518), Towards Agentic Embodied Intelligence, [website](https://agenticei.github.io/AEI-Survey-page/)
  **Survey scope**

- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.41406), Look Before You Jump In: A Closed-Loop Benchmark of Household Hazards for VLM Agents and VLAs, [GitHub](https://github.com/TrustAIRLab/LBJ-Bench)
  **Evaluation**

- 🌟[arXiv 2026.11.30](https://arxiv.org/abs/2611.41314), RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds?, [website](https://rift-team.github.io), [GitHub](https://github.com/JunhaoWu7/RIFT)
  **Evaluation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.40112), Learning to Probe LLM-Generated Controllers Online with Conformally Regularized Data Sampling
  **Evaluation**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39809), Self-Improving Embodied Agents: Making the Leap from Virtual to Real Worlds, [website](http://roboprobe.org/blog/self-improving-embodied-agents/)
  **Survey scope**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39572), Agentic Robotics: A Functional Perspective
  **Survey scope**

- [arXiv 2026.11.29](https://arxiv.org/abs/2611.39431), RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving, [GitHub](https://github.com/RoboAgentLab/RoboAgentLab.github.io)
  **Survey scope**

- 🌟[arXiv 2026.11.27](https://arxiv.org/abs/2611.37268), VimRobo: Empowering Spatio-Temporal Reasoning over Long-Horizon Embodied Experience via In-Context Scene Relation Reconstruction, [website](https://atomrecur.github.io/VimRobo), [GitHub](https://github.com/AtomRecur/VimRobo)
  **Evaluation**

- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37041), RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies
  **Task · Manipulation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37053), EmbodiedMonitor: Can Embodied Agents Reliably Assess Their Own Performance?
  **Evaluation**
- [arXiv 2026.11.27](https://arxiv.org/abs/2611.37509), How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents
  **Evaluation**

- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36124), Origami as a Real-Image Benchmark for Procedural State-Transition Reasoning, NeurIPS 2026 Evaluations and Datasets Track
  **Evaluation**

- [arXiv 2026.11.26](https://arxiv.org/abs/2611.36670), LEAF: Do Agent-as-Policy Robots Notice and Fix Their Own Failures?
  **Task · Manipulation**

- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34254), Crucible: Evaluating LLM Agents in Executable Chemistry Research Environments
  **Evaluation**

- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34297), BOT-Scale: A Traceable Evaluation Methodology for Robotic Manipulation
  **Task · Manipulation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34328), LUDIUS: A Benchmark for Embodied Social Intelligence in Everyday Human-Robot Interactions, [GitHub](https://github.com/ludo-robotics-ai/ludius-bench)
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34538), Dynamic Task Update Benchmark (DTU-Bench): Evaluating Runtime Task Adaptation in Robotic Manipulation, [website](https://dtu-bench.github.io/), [GitHub](https://github.com/dtu-bench/dtu-bench.github.io)
  **Task · Manipulation**
- 🌟[arXiv 2026.11.25](https://arxiv.org/abs/2611.34849), Real2SimLab: A Unified Platform for Real-to-Simulation Transfer, [website](https://real2simhub.github.io/Real2SimLab/), [GitHub](https://github.com/Real2SimHub/Real2SimLab)
  **Evaluation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34925), One Ocean, Many Tasks: A Data-Grounded Simulation Suite and Benchmark for Marine Robotics
  **Task · Locomotion & Navigation + Interaction & Collaboration**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33705), Lab2Sim: Agentic Generation of Interactive Laboratory Equipment from Operation Videos
  **Evaluation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.33733), PROVE: Predict-to-Specify and Observe-to-Verify for Human-Aligned Evaluation of Mobile Manipulation, [website](https://sj-li.com/projects/prove/)
  **Evaluation**
- [arXiv 2026.11.25](https://arxiv.org/abs/2611.34739), Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models
  **Evaluation**
- 🌟[arXiv 2026.11.25](https://arxiv.org/abs/2611.33794), Keep or Roll Back? Out-of-Loop Judges for Self-Improving VLA and End-to-End Embodied Policies, [GitHub](https://github.com/zilin-huang/SealedLoop)
  **Evaluation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32185), OVOK: A Recursive Self-Improving Agentic Framework for Video-Based Articulated Robot State Estimation
  **Evaluation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32683), DeCoNav-Act: Benchmarking Collective Physical Capability in Multi-Robot Mobile Manipulation
  **Evaluation**
- 🌟[arXiv 2026.11.24](https://arxiv.org/abs/2611.33054), EmbodiSafety: Benchmarking Risk Understanding and Response in Embodied AI, [GitHub](https://github.com/EmbodiSafety/EmbodiSafety)
  **Evaluation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32858), What Does a Skill Vocabulary Cost? A Closed-Loop Decomposition over Demonstrated Motions, [website](https://intuitive-robots.github.io/mpq)
  **Evaluation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.32803), MRBench: Benchmarking Physical Necessity Reasoning in Heterogeneous Multi-Robot Manipulation
  **Evaluation**
- 🌟[arXiv 2026.11.24](https://arxiv.org/abs/2611.33143), ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification, [GitHub](https://github.com/rxjfighting/ROAM-Bench)
  **Evaluation**
- [arXiv 2026.11.24](https://arxiv.org/abs/2611.33145), Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild
  **Evaluation**
- 🌟[arXiv 2026.11.24](https://arxiv.org/abs/2611.33010), Embodied AI Fails the Mirror Test: How a Simple Mirror Breaks Robot Policies, [GitHub](https://github.com/iPPLab/robodojo-mirror)
  **Evaluation**

- [arXiv 2026.11.23](https://arxiv.org/abs/2612.11870), Can Large Language Models Pilot UAVs? A Capability-Boundary Study, [website](https://dineshresearch.github.io/aerolab)
  **Evaluation**

- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31694), CATWAY: Cost-sensitive agentic three-way robot decisions with calibrated language-model confidence
  **Evaluation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31115), RUIBench: What Makes a Good Robot-Use Interface?, [website](https://showlab.github.io/RUIBench)
  **Evaluation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.31002), RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments
  **Evaluation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30989), WorldLeague: Benchmarking Physical Agency, [website](https://xyangzhou.github.io/WorldLeague)
  **Evaluation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30957), SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control
  **Evaluation**
- 🌟[arXiv 2026.11.23](https://arxiv.org/abs/2611.30555), RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation, [website](https://sjtu-deepvisionlab.github.io/RoboInF/), [GitHub](https://github.com/SJTU-DeepVisionLab/RoboInF)
  **Evaluation**
- [arXiv 2026.11.23](https://arxiv.org/abs/2611.30047), RoboLiveMem: Is Robot Memory Solved When the World Does Not Wait?, [website](https://robolivemem.github.io/)
  **Evaluation**
- 🌟[arXiv 2026.11.22](https://arxiv.org/abs/2611.29818), How Should a Home Robot Update Its Memories When Human Routines Change?, [GitHub](https://github.com/nesl/memory-for-home-robots)
  **Evaluation**
- 🌟[arXiv 2026.11.22](https://arxiv.org/abs/2611.29553), Detecting Is Not Choosing: What a World Model Needs to Keep a VLA Policy Safe, [GitHub](https://github.com/thanish009/detecting-is-not-choosing)
  **Evaluation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.28411), ScaleEvals: Scaling Generalist Policy Evaluation through Reset-Free Autonomous Play
  **Task · Manipulation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27467), ROSWORLD: When Digital Task Competence Meets Physical Execution, [GitHub](https://github.com/Miles629/ROSWORLD)
  **Evaluation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27306), γ-Scape: An Agent-Centric World for Mobile Embodied Intelligence
  **Task · Loco-Manipulation**
- 🌟[arXiv 2026.11.20](https://arxiv.org/abs/2611.27166), Mem-X: A Memory-Dependent Cross-Episode Benchmark for Vision-and-Language Navigation, [GitHub](https://github.com/NJU-R-L-Group-Embodied-Lab/Mem-X)
  **Evaluation**
- [arXiv 2026.11.20](https://arxiv.org/abs/2611.27042), RoboColiseum: Co-evolution of Simulation, Evaluation, and Models, [GitHub](https://github.com/RoboColiseum/RoboColiseum)
  **Evaluation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.25980), Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models
  **Evaluation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.26444), Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation, [GitHub](https://github.com/Mind2Act/Mind2Act_World)
  **Evaluation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26519), ACE-Brain-0.7: Learning Execution-Grounded Reasoning for Embodied Agents
  **Evaluation**
- [arXiv 2026.11.19](https://arxiv.org/abs/2611.26565), PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity
  **Evaluation**
- 🌟[arXiv 2026.11.19](https://arxiv.org/abs/2611.26613), AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control, [website](https://adu2021.github.io/blog/AgentRoboCritic/), [GitHub](https://github.com/cxcscmu/AgentRoboCritic)
  **Evaluation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24778), Counterfactual World Models: JEPAs That Reason About "What If"
  **Evaluation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24187), Worth Another Look:Constrained World-Model Planning for Visual Inspection
  **Evaluation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.24100), Lost Between Mind, Model Collaboration, and Motion: Understanding and Measuring Cross-Model Action Misalignment in Commercial Robots
  **Evaluation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23917), Vanguard: Knowing When to Trust the Draft in Speculative Vision-Language Agents
  **Evaluation**
- [arXiv 2026.11.18](https://arxiv.org/abs/2611.23816), RoboDx: Repair and Diagnosis of Faults in Robot Software
  **Evaluation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22483), Manufacturing Differential Sparsity: Planner-Hardware Co-Design for Efficient World Model Planning
  **Evaluation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.23070), PAIR: Bringing Household Robots into the Smart Home
  **Evaluation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22761), Network-Exposed Configuration Attacks on LLM-Controlled Social Robots, [GitHub](https://github.com/akingbolastanley1998-byte/reachy-personality-injection)
  **Evaluation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22453), VoxelSBFL: Voxel-Level Spectrum-Based Failure Prediction for Vision-Language-Action Models
  **Evaluation**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22291), When the World Is the Test Suite: Agentic Intelligence for the Physical World, [website](https://physicalworldagent.github.io), [GitHub](https://github.com/PhysicalWorldAgent/Awesome-PhysicalWorldAgent)
  **Survey scope**
- [arXiv 2026.11.17](https://arxiv.org/abs/2611.22138), RoboTeam: Benchmarking Vision-Based Multi-Agent Control of Many Robot Arms in Real Time
  **Evaluation**
- [arXiv 2026.11.16](https://arxiv.org/abs/2611.21485), Lost in the Hallway: Benchmarking Persistent Spatial Memory Across Revisits
  **Evaluation**
- [arXiv 2026.11.14](https://arxiv.org/abs/2611.19274), HospitalBench: Diagnosing Where and Why Embodied Agents Fail on Long Hospital Task Chains
  **Evaluation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18924), Dependable Voice Command for Multi-UAV Swarms Using Small Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18346), VLAN: Vision-Language Accessible Navigation, NeurIPS 2026 Evaluations and Datasets Track, [code](https://github.com/InSAI-Lab/VLAN)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18123), Evaluating Language Models as Spatial Priors for Object-Goal Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.13](https://arxiv.org/abs/2611.18359), Envisioning Agentic Robotics: A New Era of Robotic Systems
  **Survey scope**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16297), Hibikino-Musashi@Home 2026 Team Description Paper
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16312), Alloy: A Multi-Material Physics Engine for Robot Learning, [GitHub](https://github.com/argonrobotics-ai/alloy)
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16221), BWM-Forge: Agentic World Programming for Embodied Intelligence, [GitHub](https://github.com/Lcixs/BWM-Forge)
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17566), Grounding Object-to-Object Hazard Reasoning into 3D Risk Fields for Task-Conditioned Safety, [website](https://vlm-hazard-riskfield.github.io/)
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17549), Talk to Act: A Synthetic Multi-Turn Dialogue Benchmark for Human Intent Extraction and Action Planning in Robotics
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.17238), HEIR: Harness Egocentric Intent for Human-Robot Interactions
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16590), AstroMemBench: A Benchmark for Memory Systems in Embodied Spacecraft Agents, [GitHub](https://github.com/flyingView/AstroMemBench-v1)
  **Evaluation**
- [arXiv 2026.11.12](https://arxiv.org/abs/2611.16374), ManiLadder: Benchmarking Robot Manipulation Through a Categorized and Multi-Difficulty Level Task Ladder, [website](https://maniladder-benchmark.github.io/), [GitHub](https://github.com/maniladder-benchmark/maniladder-benchmark.github.io)
  **Task · Manipulation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=cPUMmLHDG6), Uncertainty Is the Wrong Trigger: An Exact Account of When an Agent Should Ask Before It Cannot Undo
  **Evaluation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=9HKnVoy6O0), Embodied XAI: Tracing Hierarchical Agent Decisions via 4D Spatio-Temporal Saliency
  **Evaluation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=uMkXmX3mAy), Impossible Twins: Judge-Free Measurement of Verifier False Positives in Agentic Robot Controller Search
  **Evaluation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=UPAuYhlq0Y), Recovery Credit: Evaluating Robot Decisions Under Physical-State Uncertainty
  **Evaluation**
- [CoRL workshop 2026.11.12](https://openreview.net/forum?id=z5FsJD37Dj), How Hard Are Current Robot Memory Benchmarks for Agentic Harnesses?
  **Task · Manipulation**
- [arXiv 2026.11.11](https://arxiv.org/abs/2611.15689), What World Model Does Active Object Search Need? A Study under Imperfect Detection, [GitHub](https://github.com/gokyeongryeol/BAMOS)
  **Task · Locomotion & Navigation**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.13850), Taxonomy-Agnostic Neurosymbolic Grounding of Robot Kinematics, [GitHub](https://github.com/RIS-WITH/urdf2ontology)
  **Evaluation**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.14488), Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies, [GitHub](https://github.com/bennidict23/memory-clock)
  **Task · Manipulation**
- [arXiv 2026.11.10](https://arxiv.org/abs/2611.14115), LEASH: Stay Safe in Agentic Robotics, [GitHub](https://github.com/zhuqinfeng1999/LEASH)
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13114), ASPIRE: An Agentic System-Identification Platform for Iterative Reasoning and Exploration, [GitHub](https://github.com/erik-derner/aspire-sysid)
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.13344), PneuGen: Task-Driven Agentic Co-Design of Soft Pneumatic Robots
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.11789), HolidayFactory 1.0: Simulating, Generating, and Evaluating Industrial Robot Tasks
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.12654), Correctness Boundaries of Typed Plans for Natural-Language Robot Fleet Control
  **Evaluation**
- [arXiv 2026.11.09](https://arxiv.org/abs/2611.11842), A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics, [website](https://creg-bench.github.io), [GitHub](https://github.com/creg-bench/creg-bench.github.io)
  **Evaluation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11688), Streaming Failure Forecasting: VLA Failure Monitors That Keep Learning After Deployment, [website](https://sff-research.org)
  **Evaluation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11601), Kinora: A Versioned Workflow for Text-to-Motion Generation, Robot Retargeting, and Interactive Validation, [GitHub](https://github.com/PoirotJin/kinora)
  **Evaluation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11438), When Coding Agents Get Arms: Safety Risks Across the Digital-Physical Boundary
  **Evaluation**
- [arXiv 2026.11.08](https://arxiv.org/abs/2611.11690), A Physical Testbed for Self-Driving Laboratories: Comparing Bayesian and Agentic Optimization in a Minimal Closed-Loop Color Formulation Task
  **Evaluation**
- [arXiv 2026.11.07](https://arxiv.org/abs/2611.10819), Selective Cooperative Perception via Blind Spot Reasoning and Agentic Dialogue with Vision-Language Models
  **Task · Interaction & Collaboration**
- [arXiv 2026.11.05](https://arxiv.org/abs/2611.07825), Generate-then-Rank: Learning Symbolic Goal Interpretation for Embodied Agents
  **Evaluation**
- [arXiv 2026.11.04](https://arxiv.org/abs/2611.06881), VABAR: A Variational Automation Benchmark for Agentic Robotics, [GitHub](https://github.com/BerkeleyAutomation/VABAR)
  **Task · Manipulation**
- [arXiv 2026.11.02](https://arxiv.org/abs/2611.03765), VagueBench: Benchmarking the Robustness of Embodied Agents on Ambient Context Illusions, [GitHub](https://github.com/stardreaming/VagueBench)
  **Evaluation**
- [CoRL 2026.11](https://openreview.net/forum?id=QDJCwo9pmt), Online Robot Manipulation Error Detection and Description, [website](https://omron-sinicx.github.io/Online_Robot_Error_Detection/)
  **Evaluation**
- [arXiv 2026.10.29](https://arxiv.org/abs/2610.40565), Gym-Anything for Robotics: Scaling physical simulations with digital agents, [GitHub](https://github.com/gym-anything/robotics)
  **Evaluation**
- [arXiv 2026.10.27](https://arxiv.org/abs/2610.37533), Which Hand Was Late? Diagnosis for Robot Failure Recovery in Bimanual Tool Use
  **Evaluation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.34649), RobotAgentBench: Towards Open-world Robot Autonomy, [GitHub](https://github.com/AetherLabsAI/RobotAgentBench)
  **Evaluation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.35385), EmbodiedLab: Benchmarking Embodied Agents That Act to Know, [GitHub](https://github.com/HexaFuture/EmbodiedLab)
  **Evaluation**
- [arXiv 2026.10.26](https://arxiv.org/abs/2610.36143), Program-Level Adversarial Co-Adaptive Self-Play for Robotic Security, [workshop](https://openreview.net/forum?id=LkW6BOlHMY)
  **Evaluation**
- [arXiv 2026.10.25](https://arxiv.org/abs/2610.34151), Execution Logs Sway VLM Judges of Robot Progress, [GitHub](https://github.com/sunnyadn/exec-logs-robot-judges)
  **Evaluation**
- [arXiv 2026.10.25](https://arxiv.org/abs/2610.34527), LLM4Robot-Bench: How Far Can GPT-6 Astra Go in Robotic Manipulation? A Hierarchical, Paired Sim-Real Benchmark, [GitHub](https://github.com/LLM4Robot/LLM4Robot-Bench)
  **Task · Manipulation**
- [arXiv 2026.10.24](https://arxiv.org/abs/2610.33487), ReSight: Task-Driven Self-Improving Memory for Embodied Agents
  **Evaluation**
- [arXiv 2026.10.23](https://arxiv.org/abs/2610.32978), SceneBloom: Agentic Indoor Environment Generation with Realistic and Diverse Layouts for Embodied Learning, [GitHub](https://github.com/Tinaliu0123/scenebloom)
  **Evaluation**
- [arXiv 2026.10.22](https://arxiv.org/abs/2610.31013), Multi-Tool Selection for Robotic Systems: Comparing Semantic Retrieval and LLM
  **Evaluation**
- [arXiv 2026.10.22](https://arxiv.org/abs/2610.31834), WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations
  **Evaluation**
- [arXiv 2026.10.21](https://arxiv.org/abs/2610.30108), Multimodal Embodied Agents: A Unified Capability-centric Perspective from Computer-Use to Robot-Use, [GitHub](https://github.com/showlab/Awesome-Multimodal-Embodied-Agent)
  **Survey scope**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.28585), SceneRig: An Agentic System for Simulation-Ready 3D Scene Reconstruction from Single Images, [workshop](https://openreview.net/forum?id=C3sG9bZPbs), [GitHub](https://github.com/Red-Fairy/SceneRig)
  **Evaluation**
- [arXiv 2026.10.20](https://arxiv.org/abs/2610.28381), CAPSafe: A Benchmark for Contextual Action and Plan Safety Reasoning in Embodied Agents, [GitHub](https://github.com/Youmna-H/CAPSafe)
  **Evaluation**
- [arXiv 2026.10.19](https://arxiv.org/abs/2610.26554), BetaMem: Learning to Remember a Changing World for Embodied Agents
  **Evaluation**
- [arXiv 2026.10.17](https://arxiv.org/abs/2610.24559), SocialCoAct: Enabling and Benchmarking Egocentric Social Co-Action for VLM-Based Humanoid Robots
  **Task · Interaction & Collaboration**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.22736), Spatial Memory by Agents, for Agents, [GitHub](https://github.com/BA-FA-3344/BA-FA-3344.github.io)
  **Evaluation**
- [arXiv 2026.10.15](https://arxiv.org/abs/2610.22471), Has GPT-6-Astra Achieved Embodied Intelligence?, [GitHub](https://github.com/OpenSenseNova/SenseNova-RoboRSI)
  **Evaluation**
- [arXiv 2026.10.14](https://arxiv.org/abs/2610.20442), Towards Agentic Robots: Model, Data, Environment, and Harness, [GitHub](https://github.com/chonghanqin/Awesome-Agentic-Robots)
  **Survey scope**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.17651), Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation, [GitHub](https://github.com/AIGeeksGroup/Code2Worlds-2)
  **Evaluation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.17881), Agentic Robot Creation through Generation, Verification, and Revision
  **Evaluation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.18835), RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks, [GitHub](https://github.com/robosimstudio/robosimstudio)
  **Evaluation**
- [arXiv 2026.10.13](https://arxiv.org/abs/2610.17694), HelpMeOut: A Neuropsychology-Grounded Benchmark for Error-Aware Monitoring of Household Task Execution, [CoRL 2026](https://openreview.net/forum?id=59kpavSqlw), [website](https://whrcn.github.io/HelpMeOut-Official/), [GitHub](https://github.com/whrcn/HelpMeOut-Official)
  **Evaluation**
- [arXiv 2026.10.09](https://arxiv.org/abs/2610.13403), Robot-WATCHDOG : failure detection through object-centric graph representation, [CoRL 2026](https://openreview.net/forum?id=1yL1d39r7K), [website](https://cea-list.github.io/Robot-WATCHDOG/), [GitHub](https://github.com/CEA-LIST/robot-watchdog-code)
  **Evaluation**
- [arXiv 2026.10.09](https://arxiv.org/abs/2610.13534), MAGMA-Bench: Evaluating Long-Horizon Embodied Agents under Dynamic Tasks and Execution Failures, [GitHub](https://github.com/MAGMA-rob/magma-bench)
  **Task · Manipulation**
- [arXiv 2026.10.08](https://arxiv.org/abs/2610.12561), What Should Embodied Agents Remember? Benchmarking and Evaluating Memory Modality for Embodied Agents, [GitHub](https://github.com/jimwang418/MeMoREval)
  **Evaluation**
- [alphaXiv 2026.10.07](https://www.alphaxiv.org/abs/2610.rsi-agentic-robotics), A Survey of Agentic Robotics: Toward Continual Self-Improvement, [companion repository](https://github.com/jiaming-ai/awesome-agentic-robotics)
  **Survey scope**
- [arXiv 2026.10.06](https://arxiv.org/abs/2610.07594), BiGym 2.0: Benchmarking Learned and Agent-Developed Policies for Humanoid Household Manipulation, [GitHub](https://github.com/swirl-uk/BiGym2)
  **Task · Manipulation**
- [arXiv 2026.10.05](https://arxiv.org/abs/2610.06306), Inspect Robots: Evaluating the Capabilities and Safety of Embodied AI, [GitHub](https://github.com/robocurve/inspect-robots)
  **Evaluation**
- [arXiv 2026.10.03](https://arxiv.org/abs/2610.04432), Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos, [GitHub](https://github.com/AetherLabsAI/Video2World)
  **Evaluation**
- [arXiv 2026.10.03](https://arxiv.org/abs/2610.14043), Refuses in Chat, Complies with Arms: LLM Refusal Does Not Survive Robot Control
  **Evaluation**
- [arXiv 2026.10.01](https://arxiv.org/abs/2610.00854), Are Frontier VLM Agents Ready to Be Robot Generalists? An Empirical Study with the Embodied Agent Arena, [GitHub](https://github.com/embodied-agent-arena/embodied-agent-arena)
  **Evaluation**
- [arXiv 2026.09.30](https://arxiv.org/abs/2610.00604), MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation, [GitHub](https://github.com/CognitiveAISystems/MIKASA-Robo)
  **Task · Manipulation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.36024), CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes
  **Evaluation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.35032), JRDB-AVR: An Active Visual Reasoning Benchmark for Embodied Agents in Real-World Environments, [GitHub](https://github.com/ControlNet/JRDB-AVR)
  **Evaluation**
- [arXiv 2026.09.28](https://arxiv.org/abs/2609.34567), Recent Advances in Agentic Agri-Robotic Phenotyping: A Perspective Review from Fragmented Multimodal Sensing to Unified PhenoAgent Intelligence, [GitHub](https://github.com/Owais-CodeHub/PhenoAgent)
  **Survey scope**
- [arXiv 2026.09.27](https://arxiv.org/abs/2609.33423), Large Language Models for Model-Based Robot Design
  **Evaluation**
- [arXiv 2026.09.26](https://arxiv.org/abs/2609.32801), PlanGuard: A Guardrail for Multi-Step Plan Safety in Embodied Agents
  **Evaluation**
- [arXiv 2026.09.25](https://arxiv.org/abs/2609.30971), SciHorizon-eLab: An Agentic Protocol-to-Task Compiler for Scalable Benchmarking of Scientific Embodied Agents, [GitHub](https://github.com/SciHorizon-elab/SciHorizon-elab)
  **Evaluation**
- [arXiv 2026.09.23](https://arxiv.org/abs/2609.28236), EmbodiedMemory-Bench: Benchmarking Embodied Memory for Long-Horizon Embodied Tasks
  **Evaluation**
- [arXiv 2026.09.22](https://arxiv.org/abs/2609.25636), RoboFollow: Unveiling the Instruction Following Mirage in Embodied Agents, [GitHub](https://github.com/AutoLab-SAI-SJTU/RoboFollow)
  **Evaluation**
- [arXiv 2026.09.19](https://arxiv.org/abs/2609.23103), DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation, [GitHub](https://github.com/diaggen/diaggen)
  **Evaluation**
- [arXiv 2026.09.18](https://arxiv.org/abs/2609.22538), FRAMES: Failure Recovery And Monitoring of Embodied Skills for Humanoid Loco-Manipulation
  **Evaluation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.19527), AURORA: A Natural Language-Driven Agentic Framework for Understanding, Reasoning, and Orchestrating Reliable Air-Ground Co-Simulation
  **Evaluation**
- [arXiv 2026.09.17](https://arxiv.org/abs/2609.19554), VABench: Measuring Embodied Spatial Intelligence through Visual Demonstrations, Active Perception, and Metric Control, [GitHub](https://github.com/zhangzhongbo2213/VABench)
  **Evaluation**
- [arXiv 2026.09.16](https://arxiv.org/abs/2609.18620), DeformSmith: Physics Harness-Guided Hierarchical Generation of Deformable Assets for Robot Manipulation, [GitHub](https://github.com/CAN-Lee/DeformSmith)
  **Evaluation**
- [arXiv 2026.09.15](https://arxiv.org/abs/2609.16852), CoAdapt: An LLM-based Framework for Adaptive Collaborative Perception in IIoT Robotic Swarms, [GitHub](https://github.com/houssamhh/coadapt)
  **Task · Interaction & Collaboration**
- [arXiv 2026.09.11](https://arxiv.org/abs/2609.13082), Embodied-BenchForge: A Closed-Loop Agentic Workflow for Embodied Benchmark Construction
  **Evaluation**
- [arXiv 2026.09.11](https://arxiv.org/abs/2609.13458), STAGE: Diagnosing Semantic Transfer at Grounded Execution in Embodied Agents
  **Task · Manipulation**
- [arXiv 2026.09.08](https://arxiv.org/abs/2609.08220), Bridging Language and Physics: Automated Design of Continuum Robots with Large Language Models, [GitHub](https://github.com/UNITES-Lab/AID-SR)
  **Evaluation**
- [arXiv 2026.09.07](https://arxiv.org/abs/2609.07047), MEMOBench: A Process Level Memory Benchmark for Robotic Manipulation, [GitHub](https://github.com/Collab-Gen/MEMOBench)
  **Task · Manipulation**
- [arXiv 2026.09.05](https://arxiv.org/abs/2609.05927), GIF: Agentic Generation of Interactive and Functional Object Compositions for Robot Learning, [GitHub](https://github.com/fufumeichi/gif-project-page)
  **Evaluation**
- [arXiv 2026.09.04](https://arxiv.org/abs/2609.05178), LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models, [GitHub](https://github.com/liulin815/LIBERO-Recovery)
  **Task · Manipulation**
- [arXiv 2026.09.03](https://arxiv.org/abs/2609.03276), R2S-Eval: Robot Evaluation with Real-to-Sim Calibration via Vision-Language Models, [GitHub](https://github.com/R2S-Eval/R2S-Eval.github.io)
  **Evaluation**
- [arXiv 2026.09.03](https://arxiv.org/abs/2609.03611), FailBench: How Reliable are VLMs at Judging Robot Task Success?, [GitHub](https://github.com/Metric-AI-Lab/failbench)
  **Evaluation**
- [arXiv 2026.09.01](https://arxiv.org/abs/2609.00619), DSG: Dynamic 3D Scene Graph Construction for Embodied Agents in Changing Indoor Environments
  **Evaluation**
- [arXiv 2026.08.28](https://arxiv.org/abs/2608.28437), LUCID: An Agentic AI Framework on Digital-Twin in the Loop for QoS-Guaranteeing Robotic Control
  **Evaluation**
- [arXiv 2026.08.28](https://arxiv.org/abs/2608.28266), CoCoBench: A Cooperative Coordination Benchmark for Embodied Multi-Agent Task Planning, [GitHub](https://github.com/AgibotGeneral/CoCoBench)
  **Task · Interaction & Collaboration**
- [arXiv 2026.08.25](https://arxiv.org/abs/2608.25091), Auto-Policy, not Auto-Skill: Compiled Agent Skills for the Physical World
  **Evaluation**
- [arXiv 2026.08.24](https://arxiv.org/abs/2608.23839), Resilience Matters for Embodied Agents System: New Metrics, Systematic Evaluation, and Optimization
  **Evaluation**
- [arXiv 2026.08.18](https://arxiv.org/abs/2608.17386), MANIGUARD: A Benchmark and Data Suite for Specification-Grounded Safety Evaluation and Improvement of Robotic Manipulation, [GitHub](https://github.com/NU-IDEAS-Lab/ManiGuard)
  **Task · Manipulation**
- [arXiv 2026.08.17](https://arxiv.org/abs/2608.16843), Security of Foundation-Model-Powered Embodied Agents: Attack Surfaces, Attacks, Defenses, and Evaluation
  **Survey scope**
- [arXiv 2026.08.13](https://arxiv.org/abs/2608.12743), Spatial Memory Agent: Experience-Grounded Procedural Memory for Spatial Intelligence
  **Evaluation**
- [arXiv 2026.08.08](https://arxiv.org/abs/2608.08036), Compiling and Benchmarking Task-State Horizons for Embodied Agents
  **Evaluation**
- [arXiv 2026.08.03](https://arxiv.org/abs/2608.01851), Weights or Skills? A Survey of Robot-Learning Techniques: from Action-Predicting Weights to Robots that Write their Own Skills
  **Survey scope**
- [arXiv 2026.07.26](https://arxiv.org/abs/2608.07533), MetaSpace: Metamorphic Testing for Spatial Cognition in Embodied Agents, [GitHub](https://github.com/gengyang-xu/MetaSpaceCode)
  **Evaluation**
- [arXiv 2026.07.24](https://arxiv.org/abs/2607.22014), Zero-Shot Mission-Level Evaluation for Aerial MLLM Agents, [GitHub](https://github.com/FraunhoferIVI/MissionBench)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.22](https://arxiv.org/abs/2607.19695), NavVerse: Benchmarking Indoor-to-Outdoor Embodied Navigation in Continuous Robot Simulation, [CoRL 2026](https://openreview.net/forum?id=0rvhGgRYjx)
  **Task · Locomotion & Navigation**
- [arXiv 2026.07.21](https://arxiv.org/abs/2607.19190), Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents, [workshop](https://openreview.net/forum?id=G9RmahESMC), [GitHub](https://github.com/agentic-real2sim/agentic_real2sim)
  **Evaluation**
- [arXiv 2026.07.17](https://arxiv.org/abs/2607.15641), IMBench: A Benchmark for Intuitive Robotic Manipulation, [CoRL 2026](https://openreview.net/forum?id=GRyPwVAxpq), [website](https://imbench.org/)
  **Task · Manipulation**
- [arXiv 2026.07.16](https://arxiv.org/abs/2607.14919), Human-Robot Interaction in GenAI Architectures via the Agent-Client Protocol
  **Evaluation**
- [arXiv 2026.07.16](https://arxiv.org/abs/2607.14543), SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents
  **Evaluation**
- [arXiv 2026.07.11](https://arxiv.org/abs/2607.10350), ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory
  **Evaluation**
- [arXiv 2026.07.10](https://arxiv.org/abs/2607.09330), Communication-Efficient Digital-Twin Coordination for Heterogeneous LLM Embodied Agents over Computing Power Networks
  **Task · Interaction & Collaboration**
- [arXiv 2026.07.08](https://arxiv.org/abs/2607.07459), EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI, [GitHub](https://github.com/HorizonRobotics/EmbodiedGen)
  **Evaluation**
- [arXiv 2026.07.05](https://arxiv.org/abs/2607.04434), RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies, [GitHub](https://github.com/RoboDojo-Benchmark/RoboDojo)
  **Task · Manipulation**
- [arXiv 2026.06.30](https://arxiv.org/abs/2607.00218), EgoSafetyBench: A Diagnostic Egocentric Video Benchmark for Evaluating Embodied VLMs as Runtime Safety Guards, [GitHub](https://github.com/AIM-Intelligence/EgoSafetyBench)
  **Evaluation**
- [arXiv 2026.06.29](https://arxiv.org/abs/2607.13049), SPINE: Bridging the Cyber-Physical Gap with Agentic AI, [GitHub](https://github.com/MAGICS-LAB/SPINE-web)
  **Evaluation**
- [arXiv 2026.06.29](https://arxiv.org/abs/2606.30109), TacEvo: Self-Evolving Architecture Discovery for Robotic Tactile Perception via LLM-Driven Quality-Diversity Search, [GitHub](https://github.com/LannWei/TacEvo)
  **Evaluation**
- [arXiv 2026.06.26](https://arxiv.org/abs/2606.27929), When Multi-Robot Systems Meet Agentic AI:Towards Embodied Collective Intelligence
  **Survey scope**
- [arXiv 2026.06.20](https://arxiv.org/abs/2606.22142), RoboLineage: Agent-Native Data Lifecycle Governance Across Robot Policy Iterations, [GitHub](https://github.com/robolineage/robolineage)
  **Evaluation**
- [arXiv 2026.06.19](https://arxiv.org/abs/2606.21386), VLA-FAIL: Efficient Task Failure Detection for Finetuned Vision-Language-Action Models, [CoRL 2026](https://openreview.net/forum?id=mg7X6SFE75), [website](https://vla-fail.github.io/vla-fail-2026), [GitHub](https://github.com/vla-fail/vla-fail-2026)
  **Evaluation**
- [arXiv 2026.06.17](https://arxiv.org/abs/2606.18960), Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation, [CoRL 2026](https://openreview.net/forum?id=f9grq4Ncx9)
  **Evaluation**
- [arXiv 2026.06.11](https://arxiv.org/abs/2606.13673), SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning, [GitHub](https://github.com/NVlabs/SpatialClaw)
  **Evaluation**
- [arXiv 2026.06.10](https://arxiv.org/abs/2606.11909), Embodied-BenchClaw: An Autonomous Multi-Agent System for Embodied Spatial Intelligence Benchmark Construction, [GitHub](https://github.com/EurecaMoment/BenchClaw)
  **Evaluation**
- [arXiv 2026.06.08](https://arxiv.org/abs/2606.09416), Harness Engineering for Physical AI: Robot Middleware Is the Harness Layer, [GitHub](https://github.com/csi-dgist/ros2-harness-profile)
  **Evaluation**
- [arXiv 2026.06.05](https://arxiv.org/abs/2606.06832), STRIPS-WM: Learning Grounded Propositional STRIPS-style World Models from Images, [CoRL 2026](https://openreview.net/forum?id=FVPhDDjumI), [website](https://elpislab.org/projects/strips-wm/)
  **Task · Manipulation**
- [arXiv 2026.06.04](https://arxiv.org/abs/2606.05533), What Objects Enable, Not What They Are: Functional Latent Spaces for Affordance Reasoning, [CoRL 2026](https://openreview.net/forum?id=8QEFjWSgyu), [website](https://A4Dance-reasoning.github.io), [GitHub](https://github.com/a4dance-reasoning/a4dance-reasoning.github.io)
  **Evaluation**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.03374), eMEM: A Hybrid Spatio-Temporal Memory System For Embodied Agents
  **Evaluation**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.03678), EvoDrive: Pareto Evolution for Safety-Critical Autonomous Driving via Self-Improving LLM Agents, [CoRL 2026](https://openreview.net/forum?id=oMvcKDFLRA), [GitHub](https://github.com/tongnie/EvoDrive)
  **Task · Locomotion & Navigation**
- [arXiv 2026.06.02](https://arxiv.org/abs/2606.28345), Auditing LLM-Governed Social Robots with Culture-Specific Moral Gradients
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.29](https://arxiv.org/abs/2606.00267), StressDream: Steering Video World Models for Robust Policy Evaluation and Improvement, [CoRL 2026](https://openreview.net/forum?id=9uM5JbXz4T), [website](https://stressdream.github.io/), [GitHub](https://github.com/CMU-IntentLab/StressDream)
  **Evaluation**
- [arXiv 2026.05.29](https://arxiv.org/abs/2605.31196), Probing Collision Grounding in Vision-Language Models for Safe Human-Robot Collaboration, [CoRL 2026](https://openreview.net/forum?id=hvArz6F8eA), [website](https://jun25336-bit.github.io/TouchSafeBench/), [GitHub](https://github.com/jun25336-bit/TouchSafeBench)
  **Task · Interaction & Collaboration**
- [arXiv 2026.05.28](https://arxiv.org/abs/2605.30326), RoboWits: Unexpected Challenges for Robotic Creative Problem Solving, [GitHub](https://github.com/UMass-Embodied-AGI/RoboWits)
  **Task · Manipulation**
- [arXiv 2026.05.25](https://arxiv.org/abs/2605.25832), When Search Becomes Memory: Accelerating Robot Design Discovery with Self-Evolving Skills, [GitHub](https://github.com/wangyf9/Auto-Robotist)
  **Evaluation**
- [arXiv 2026.05.25](https://arxiv.org/abs/2605.25653), When Agents Control Robots: A Zero Trust Policy Model for Agentic Cyber-Physical Systems
  **Evaluation**
- [arXiv 2026.05.19](https://arxiv.org/abs/2605.20544), The Yes-Man Syndrome: Benchmarking Abstention in Embodied Robotic Agents, [GitHub](https://github.com/purseclab/RoboAbstention)
  **Evaluation**
- [arXiv 2026.05.18](https://arxiv.org/abs/2605.18727), DexHoldem: An Agentic Robotics Benchmark for Dexterous Manipulation in Texas Hold'em, [GitHub](https://github.com/DexHoldem/Dexholdem)
  **Task · Manipulation**
- [arXiv 2026.05.14](https://arxiv.org/abs/2605.14398), ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction, [GitHub](https://github.com/uwsbel/chrono-agentic-website)
  **Evaluation**
- [arXiv 2026.05.14](https://arxiv.org/abs/2605.14700), SR-Platform: An Agentic Pipeline for Natural Language-Driven Robot Simulation Environment Synthesis
  **Evaluation**
- [arXiv 2026.05.14](https://arxiv.org/abs/2605.15187), Articraft: An Agentic System for Scalable Articulated 3D Asset Generation, [GitHub](https://github.com/articraftresearch/Articraft)
  **Evaluation**
- [arXiv 2026.05.11](https://arxiv.org/abs/2605.10921), RoboMemArena: A Comprehensive and Challenging Robotic Memory Benchmark, [GitHub](https://github.com/OpenHelix-Team/RoboMemArena)
  **Task · Manipulation**
- [arXiv 2026.05.10](https://arxiv.org/abs/2605.09423), SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning
  **Task · Locomotion & Navigation**
- [arXiv 2026.05.04](https://arxiv.org/abs/2605.02983), Human-in-the-Loop Uncertainty Analysis in Self-Adaptive Robots Using LLMs, [GitHub](https://github.com/Simula-COMPLEX/uncertax)
  **Evaluation**
- [arXiv 2026.05.04](https://arxiv.org/abs/2605.03111), Benchmarking Local Language Models for Social Robots using Edge Devices
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.29](https://arxiv.org/abs/2604.26577), Benchmarking the Safety of Large Language Models for Robotic Health Attendant Control, [GitHub](https://github.com/kztakemoto/RHASafety)
  **Task · Interaction & Collaboration**
- [arXiv 2026.04.13](https://arxiv.org/abs/2604.11174), EmbodiedGovBench: A Benchmark for Governance, Recovery, and Upgrade Safety in Embodied Agent Systems, [GitHub](https://github.com/s20sc/embodied-gov-bench)
  **Evaluation**
- [arXiv 2026.04.09](https://arxiv.org/abs/2604.07705), Vision-Language Navigation for Aerial Robots: Towards the Era of Large Language Models
  **Survey scope**
- [arXiv 2026.04.08](https://arxiv.org/abs/2604.07034), KITE: Keyframe-Indexed Tokenized Evidence for VLM-Based Robot Failure Analysis, [GitHub](https://github.com/m80hz/kite)
  **Evaluation**
- [arXiv 2026.03.23](https://arxiv.org/abs/2603.21726), LSAI: A Large Small AI Model Codesign Framework for Agentic Robot Scenarios
  **Task · Interaction & Collaboration**
- [arXiv 2026.03.21](https://arxiv.org/abs/2603.20827), Swim2Real: Vision-Language Models for Simulator Calibration of a Soft Robotic Fish, [GitHub](https://github.com/kevinxqiu/swim2real)
  **Task · Locomotion & Navigation**
- [arXiv 2026.03.17](https://arxiv.org/abs/2603.16537), Designing for Disagreement: Front-End Guardrails for Assistance Allocation in LLM-Enabled Robots
  **Evaluation**
- [arXiv 2026.03.13](https://arxiv.org/abs/2603.13100), Evaluating VLMs' Spatial Reasoning Over Robot Motion: A Step Towards Robot Planning with Motion Preferences
  **Evaluation**
- [arXiv 2026.03.12](https://arxiv.org/abs/2603.11975), HomeSafe-Bench: Evaluating Vision-Language Models on Unsafe Action Detection for Embodied Agents in Household Scenarios, [GitHub](https://github.com/pujiayue/HomeSafe-Bench)
  **Evaluation**
- [arXiv 2026.03.04](https://arxiv.org/abs/2603.04639), RoboMME: Benchmarking and Understanding Memory for Robotic Generalist Policies, [GitHub](https://github.com/RoboMME/robomme_benchmark)
  **Task · Manipulation**
- [arXiv 2026.03.02](https://arxiv.org/abs/2603.01505), FATE: Closed-Loop Feasibility-Aware Task Generation with Active Repair for Physically Grounded Robotic Curricula
  **Evaluation**
- [arXiv 2026.02.25](https://arxiv.org/abs/2602.22452), CWM: Contrastive World Models for Action Feasibility Learning in Embodied Agent Pipelines
  **Evaluation**
- [arXiv 2026.02.23](https://arxiv.org/abs/2602.19983), Contextual Safety Reasoning and Grounding for Open-World Robots, [GitHub](https://github.com/KumarRobotics/CORE)
  **Evaluation**
- [arXiv 2026.02.18](https://arxiv.org/abs/2602.16444), RoboGene: Diversity-Driven Agentic Task Generation Framework for VLA Pre-training, [GitHub](https://github.com/RoboGene-Boost-VLA/RoboGene-Boost-VLA.github.io)
  **Evaluation**
- [arXiv 2026.02.16](https://arxiv.org/abs/2602.14438), RoboSolver: A Multi-Agent Large Language Model Framework for Solving Robotic Arm Problems
  **Evaluation**
- [arXiv 2026.02.16](https://arxiv.org/abs/2602.14968), PhyScensis: Physics-Augmented LLM Agents for Complex Physical Scene Arrangement, [GitHub](https://github.com/physcensis/physcensis.github.io)
  **Evaluation**
- [arXiv 2026.02.12](https://arxiv.org/abs/2602.12405), Self-Refining Vision Language Model for Robotic Failure Detection and Reasoning
  **Evaluation**
- [arXiv 2026.02.09](https://arxiv.org/abs/2602.09153), SceneSmith: Agentic Generation of Simulation-Ready Indoor Scenes, [GitHub](https://github.com/nepfaff/scenesmith)
  **Evaluation**
- [arXiv 2026.02.02](https://arxiv.org/abs/2602.01640), A2Eval: Agentic and Automated Evaluation for Embodied Brain
  **Evaluation**
- [arXiv 2026.01.21](https://arxiv.org/abs/2601.14622), Probing Prompt Design for Socially Compliant Robot Navigation with Vision Language Models
  **Task · Locomotion & Navigation**
- [arXiv 2026.01.16](https://arxiv.org/abs/2601.11801), RobotDesignGPT: Automated Robot Design Synthesis using Vision Language Models
  **Evaluation**
- [arXiv 2025.12.31](https://arxiv.org/abs/2512.24851), VLN-MME: Diagnosing MLLMs as Language-guided Visual Navigation agents, [GitHub](https://github.com/billzhao1030/VLN-MME)
  **Task · Locomotion & Navigation**
- [arXiv 2025.12.23](https://arxiv.org/abs/2512.20083), Detecting Non-Optimal Decisions of Embodied Agents via Diversity-Guided Metamorphic Testing
  **Evaluation**
- [arXiv 2025.12.17](https://arxiv.org/abs/2601.02377), Trust in LLM-controlled Robotics: a Survey of Security Threats, Defenses and Challenges
  **Survey scope**
- [arXiv 2025.12.16](https://arxiv.org/abs/2512.14442), A4-Agent: An Agentic Framework for Zero-Shot Affordance Reasoning, [GitHub](https://github.com/EnVision-Research/A4-Agent)
  **Evaluation**
- [arXiv 2025.12.11](https://arxiv.org/abs/2512.10394), RoboNeuron: A Middle-Layer Infrastructure for Agent-Driven Orchestration in Embodied AI, [GitHub](https://github.com/guanweifan/RoboNeuron)
  **Evaluation**
- [arXiv 2025.12.01](https://arxiv.org/abs/2512.01946), Guardian: Detecting Robotic Manipulation Failures with Vision-Language Models, [GitHub](https://github.com/paulpacaud/Guardian-FailCot)
  **Evaluation**
- [arXiv 2025.11.28](https://arxiv.org/abs/2511.23055), MindPower: Enabling Theory-of-Mind Reasoning in VLM-based Embodied Agents
  **Task · Interaction & Collaboration**
- [arXiv 2025.11.24](https://arxiv.org/abs/2511.18685), Beyond Description: Cognitively Benchmarking Fine-Grained Action for Embodied Agents, [GitHub](https://github.com/CFG-Bench/CFG-Bench)
  **Evaluation**
- [arXiv 2025.11.21](https://arxiv.org/abs/2511.17178), Efficient Robot Design with Multi-Objective Black-Box Optimization and Large Language Models
  **Evaluation**
- [arXiv 2025.11.21](https://arxiv.org/abs/2511.17384), IndustryNav: Evaluating Spatial Reasoning and Safety of Embodied Agents in Dynamic Industrial Navigation
  **Task · Locomotion & Navigation**
- [arXiv 2025.10.13](https://arxiv.org/abs/2510.10912), More than A Point: Capturing Uncertainty with Adaptive Affordance Heatmaps for Spatial Grounding in Robotic Tasks, [CoRL 2026](https://openreview.net/forum?id=xOhVCWilYJ), [website](https://robo-map.github.io/), [GitHub](https://github.com/xyshao23/RoboMAP)
  **Evaluation**
- [arXiv 2025.09.25](https://arxiv.org/abs/2509.21651), Can AI Perceive Physical Danger and Intervene?, [CoRL 2026](https://openreview.net/forum?id=7BXJJYw05E), [website](https://asimov-benchmark.github.io/v2)
  **Evaluation**
