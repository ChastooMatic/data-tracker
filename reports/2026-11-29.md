# arXiv Daily Digest: 2026-11-29

**38 new paper(s)** since the last run.

## Computer Vision (38)

- **[AnyCam: Anything Can Represent Camera for Video Generation](https://arxiv.org/abs/2611.34944)**  
  _Weijie Lyu, Zhixin Shu, Yuntian Ke et al._ · `cs.CV` · 2026-11-25  
  Camera-controlled video generation re-renders a video along a target camera trajectory, yet moving the camera around an object, the most natural way to change the viewpoint of an object-centric scene, remains difficult. Existing methods condition either on camera parameters, which are scale-ambiguous in monocular video, or on explicit geometry such as warped point clouds or depth, which breaks…
- **[Tracking Any Point with Agentic Visual Reasoning](https://arxiv.org/abs/2611.34943)**  
  _Xuweiyi Chen, Jin Yao, Linzhan Mou et al._ · `cs.CV` · 2026-11-25  
  A general-purpose Vision-Language Model (VLM) has surpassed expert vision models in many domains such as object detection and video recognition. However, point correspondence is known to be challenging for VLMs since it goes beyond object-level recognition: it requires pixel-level localization of the same physical surface point across observations, even when appearance changes or the point…
- **[Improving and Expanding Video Editing Capabilities Without Videos](https://arxiv.org/abs/2611.34941)**  
  _Ji Xie, Yanhao Jia, Xiangpeng Yang et al._ · `cs.CV` · 2026-11-25  
  Image editing models can follow a wide range of instructions, but video editing models still lag behind, limited in part by the difficulty of collecting paired source and edited videos. Is it possible to transfer advanced image editing capabilities to video editors without new paired videos? We introduce Image-to-Video Transfer (I2VT), which improves pretrained video editors and expands them to…
- **[LuxAvatar: Real-Time Relightable Head Avatars via Causal Neural Shading of 3D Intrinsic Proxies](https://arxiv.org/abs/2611.34940)**  
  _Yipengjing Sun, Chenyang Wang, Boyao Zhou et al._ · `cs.CV` · 2026-11-25  
  We present LuxAvatar, a feed-forward framework for real-time head avatar animation and relighting from a single portrait. To achieve both 3D controllability and complex facial light transport, we factorize avatar synthesis into an animatable 3D intrinsic Gaussian proxy and a causal autoregressive neural shader. This proxy disentangles canonical geometry and reflectance attributes, rapidly…
- **[A Mesh for Every Moment](https://arxiv.org/abs/2611.34939)**  
  _Roy Or-El, Jeong Joon Park, Ira Kemelmacher-Shlizerman_ · `cs.CV` · 2026-11-25  
  We present MEMO (a Mesh for Every MOment), a method that reconstructs the geometry of complete dynamic scenes, captured by multiple synchronized cameras, and extracts a mesh at every frame. Existing dynamic Gaussian splatting methods either model appearance alone or target isolated objects segmented by foreground masks, and all of them recover meshes by TSDF fusion or Poisson reconstruction,…
- **[DynMF2: Rigid Motion Factorization by Expectation-Maximization for Monocular 4D Reconstruction and Motion Segmentation](https://arxiv.org/abs/2611.34931)**  
  _Agelos Kratimenos, Yile Hua, Kostas Daniilidis_ · `cs.CV` · 2026-11-25  
  A single casual video leaves a moving scene under-determined: a point seen once from each place can slide toward or away from the camera and still match every frame. We constrain the reconstruction with the structure of the motion itself. Building on DynMF, we model a scene's motion as a handful of SE(3) trajectories, each rigid, and let every point follow one of them alone, never a blend.…
- **[High-Fidelity Image Matting with Pixel-Space Diffusion Transformers](https://arxiv.org/abs/2611.34929)**  
  _Baihan Yang, Xin Lin, Yufan Wei et al._ · `cs.CV` · 2026-11-25  
  Diffusion models have shown strong potential for image matting by transferring generative priors learned from large-scale pretraining. However, existing approaches largely rely on latent diffusion models, whose compressed representations and VAE-based reconstruction introduce a mismatch with the high-frequency precision required for matting. We present PixelMatte, a framework that adapts…
- **[Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](https://arxiv.org/abs/2611.34914)**  
  _Agelos Kratimenos, Kostas Daniilidis, Evangelos Chatzipantazis_ · `cs.RO` · 2026-11-25  
  Vision-language-action models (VLAs) are capable low-level controllers, but they tie where objects go to the layouts they were trained on: when objects are moved or obstacles block the way, they carry them to the wrong place or into collisions. Fine-tuning on new layouts needs robot data for each one and erodes skills the model already has. We introduce Cairn, which keeps the VLA frozen and…
- **[LiveVAE: Causal Window Attention Makes Efficient Streaming Video VAE](https://arxiv.org/abs/2611.34912)**  
  _Jiachen An, Sijie Zhao, Le Li et al._ · `cs.CV` · 2026-11-25  
  While video diffusion models have grown faster and increasingly streamable, the video VAE remains a primary latency bottleneck across interactive generation and editing pipelines. Existing VAEs and their acceleration methods rely mainly on heavy convolutions or full frame attention, and most focus only on decoding, leaving encoding costly for streaming conditional generation and editing. This…
- **[Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](https://arxiv.org/abs/2611.34907)**  
  _Shaoteng Liu, Shuai Yang, Wei Huang et al._ · `cs.CV` · 2026-11-25  
  Real-time autoregressive video generators stream minutes of video and accept new prompts on the fly, but struggle to keep people, objects, and places consistent over a long interactive story. Agent systems provide such memory for offline multi-shot generation, yet they read the whole script in advance, plan each shot before generating it, and regenerate failed shots, which a live stream does not…
- **[ProbFaS: Probabilistic Video Frame Selection for MLLMs via Multi-Fidelity Calibration](https://arxiv.org/abs/2611.34903)**  
  _Tianru Zhang, Mayank Nautiyal, Hugo Eidmann et al._ · `cs.CV` · 2026-11-25  
  Processing long videos with multimodal large language models (MLLMs) is prohibitively expensive, making informative frame selection essential for accurate video understanding. The default uniform sampling often misses task-relevant keyframes, while recent training-free selectors instead pick frames by how well each one matches the question under an image-text alignment (ITA) score. However, we…
- **[FineDex: Bridging Fine-Grained Human-Object Interaction Generation to Dexterous Humanoid Manipulation](https://arxiv.org/abs/2611.34884)**  
  _Yujia Zeng, Yuxin Chen, Yuzhen Song et al._ · `cs.RO` · 2026-11-25  
  Dexterity is, at its core, finger-level control, yet existing dexterous manipulation and human-object interaction (HOI) generation methods rarely let one specify how an interaction is performed: five-fingered hands are often reduced to grippers, or finger usage is copied from individual human demonstrations. We present FineDex, a framework that makes finger-level intent both expressible and…
- **[Towards Closing the Performance Gap in Cross-Modal Place Recognition](https://arxiv.org/abs/2611.34877)**  
  _Ofer Idan, Dan Badur, Yoli Shavit_ · `cs.CV` · 2026-11-25  
  Cross-modal place recognition (CMPR) matches natural language descriptions against databases of geo-tagged reference images, enabling localization without visual queries. Despite its potential for language-guided navigation, existing vision-language models lag far behind visual place recognition (VPR) baselines, even after task adaptation. Unlike general-purpose text-to-image retrieval, place…
- **[BOP-Refer: Benchmark for Monocular 3D and 2D Object Grounding](https://arxiv.org/abs/2611.34862)**  
  _Tomas Hodan, Vineet Bhat, Martin Sundermeyer et al._ · `cs.CV` · 2026-11-25  
  We introduce BOP-Refer, the first benchmark for monocular 3D and 2D grounding of everyday and industrial objects sourced from 9 diverse BOP datasets. We pair images from these datasets with VLM-generated and human-verified referring expressions, and derive accurate ground-truth 3D and 2D bounding boxes of the referred objects from their 3D models and 6DoF pose annotations. Our systematic…
- **[DocDUR-Net: Degradation-Aware Unified Document Image Restoration](https://arxiv.org/abs/2611.34860)**  
  _Haowei Xu, Peirong Zhang, Xuhan Zheng et al._ · `cs.CV` · 2026-11-25  
  Captured document images often suffer from diverse degradations caused by uncontrolled imaging conditions, which reduce readability and obscure fine text structures. Single-degradation restoration methods are usually trained and deployed for individual degradation types, and therefore require model selection before restoration. Unified restoration models alleviate the need to maintain multiple…
- **[TIDE-Flow: Fine-Grained Temporal Evidence and Structured Displacement Matching for Spike Optical Flow](https://arxiv.org/abs/2611.34854)**  
  _Hanwen Liang, Wenxuan Liu, Wenxin Huang et al._ · `cs.CV` · 2026-11-25  
  Spike cameras capture high-speed motion through an integrate-and-fire mechanism, providing fine-grained temporal observations without exposure blur. However, their binary streams encode accumulated illumination rather than instantaneous intensity, making reliable motion estimation challenging. Existing spike-based methods exploit temporal aggregation to construct motion representations, but this…
- **[Real2SimLab: A Unified Platform for Real-to-Simulation Transfer](https://arxiv.org/abs/2611.34849)**  
  _Yongchang Zhang, Jie Huang, Yunhe Ni et al._ · `cs.RO` · 2026-11-25  
  Real-to-simulation transfer, which builds simulations from real-world observations, has long been studied in research and industry. Recently, coding agents have become capable of generating simulation programs from video recordings, and several benchmarks have been proposed to evaluate them. However, each individual benchmark defines its own inputs, deliverables, and scoring pipeline. This leads…
- **[Probing Visual Idiosyncrasies in Text-to-Image Models](https://arxiv.org/abs/2611.34843)**  
  _Yongqian Peng, Hongjie Li, Yichao Zhou et al._ · `cs.CV` · 2026-11-25  
  Text-to-Image (T2I) models turn short text descriptions into images, and the leading models now produce images of comparable visual quality. Whether their outputs still carry model-specific characteristics matters for attribution, for model comparison beyond aggregate quality, and for evaluations that assume anonymity. We ask whether images from frontier T2I models can still be classified by…
- **[Diffusion Steering via Adaptive Reward Estimation and Resampling](https://arxiv.org/abs/2611.34839)**  
  _Abinitha Gourabathina, Sana Tonekaboni, Marzyeh Ghassemi et al._ · `cs.CV` · 2026-11-25  
  Text-to-image diffusion models can generate images that satisfy complex prompts, yet often produce images that omit requested objects, attributes, or relationships. We ask if models can more reliably generate text-aligned images by redistributing probability toward their more successful outcomes. We propose TrailMix, a training-free method that uses the base model's distribution of possible…
- **[Beyond Feature Fusion: Sensor-Grounded Semantic-Spiking Learning for Robust Object Detection](https://arxiv.org/abs/2611.34828)**  
  _Hanwen Liang, Wenxuan Liu, Wenxin Huang et al._ · `cs.CV` · 2026-11-25  
  Underexposure weakens object details, and overexposure obscures boundaries. Spike cameras encode light into high-frequency binary streams. Long-window spike counts give stable appearance cues, while short observations reveal changes in firing rates from sparse measurements. We propose SPIRE, a sensor-grounded semantic-spiking framework for illumination-robust object detection from a single spike…
- **[HOG-WAM: Improving Visual Robustness through Future Gradient Prediction](https://arxiv.org/abs/2611.34811)**  
  _Boxuan Dong, Yupeng Qian, Ying Wu et al._ · `cs.CV` · 2026-11-25  
  World-action models jointly predict future observations and actions, yet visual corruption can disrupt the resulting policies. We introduce HOG-WAM, which adds future Histograms of Oriented Gradients (HOG) as structural supervision derived directly from demonstration images. An auxiliary HOG diffusion transformer (DiT) module reads RGB features through asymmetric attention, allowing its…
- **[WorldExpand: Building Coherent 3D Worlds via Sparse Joint Panoramic Expansion](https://arxiv.org/abs/2611.34810)**  
  _Yuyang Yin, Chenjie Cao, Xuhui Zuo et al._ · `cs.CV` · 2026-11-25  
  Constructing complete 3D worlds from a single panorama is challenging because large portions of the scene remain unobserved. Existing panoramic-video methods expand spatial coverage through dense sequential generation, but neighboring frames contain substantial redundancy, long trajectories accumulate errors, and independently generated directions may be inconsistent. We present WorldExpand,…
- **[CIRKDV2: Cross-Image Relational Knowledge Distillation with Contextual Modeling for Efficient Semantic Segmentation](https://arxiv.org/abs/2611.34795)**  
  _Chuanguang Yang, Yu Wang, Chengqing Yu et al._ · `cs.CV` · 2026-11-25  
  Existing Knowledge Distillation (KD) methods for semantic segmentation often guide the student to mimic the teacher's structured information generated from an individual image. However, they ignore the global semantic relations across various images that are valuable for KD. This paper proposes Cross-Image Relational KD V2 (CIRKDV2), which focuses on transferring structured pixel-to-pixel,…
- **[SceneDesigner3D: Agentic Evolutionary Search for Principled Rearrangement of 3D Indoor Scenes](https://arxiv.org/abs/2611.34783)**  
  _Chandan Yeshwanth, Angela Dai_ · `cs.CV` · 2026-11-25  
  Scene rearrangement is an essential task for 3D content creation applications, requiring generation of diverse, aesthetic and functional scene rearrangements. We present SceneDesigner3D, an agentic evolutionary search method for 3D indoor scene rearrangement that systematically explores the design space of 3D scenes and generates multiple solutions according to common interior design principles.…
- **[Generation as Reverse Encoding](https://arxiv.org/abs/2611.34782)**  
  _Cheng Shi, Sibei Yang, Hanzhong Guo et al._ · `cs.CV` · 2026-11-25  
  Pretrained visual representations accelerate generative learning by abstracting away appearance and spatial detail. Yet the same abstraction makes the return to pixels far harder, shifting much of the burden onto a larger decoder. We ask why the representation-to-pixel path should be learned independently when the encoder already provides a learned pixel-to-semantics path (the semantic encoding…
- **[SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator](https://arxiv.org/abs/2611.34750)**  
  _Xiang Li, Hongyu Zhou, Ya-Li Li et al._ · `cs.RO` · 2026-11-25  
  LLM agents have made remarkable progress in robot manipulation, yet they suffer from expensive inference, dense step-by-step control, and tool bottlenecks. We introduce SOLVE, a training-free, versatile and efficient agent policy: a multimodal LLM agent writes a sparse, ordered sequence of 6-DoF end-effector keyposes per call, observes the result, and writes the next, while a motion planner…
- **[WorldInteract: Controllable Streaming Video Generation for Multi-Material Interactions](https://arxiv.org/abs/2611.34730)**  
  _Ahmed Hatem, Caoliwen Wang, Robert Hoang et al._ · `cs.CV` · 2026-11-25  
  Video world models aim to create interactive physical worlds that capture how diverse materials move and interact. Yet material-dependent dynamics remain underexplored in controllable video generation, limiting reliable control in scenes with different materials. We present WorldInteract, a streaming video generation framework that decomposes cross-material interaction into material-dependent…
- **[Reading, Not Adapting: Unlocking Frozen Visual Knowledge for AI-Generated Image Detection](https://arxiv.org/abs/2611.34719)**  
  _Yuncheng Guo, Ying Dong, Xiaodong Gu_ · `cs.CV` · 2026-11-25  
  Generalization to unseen image generators has driven efforts to adapt pretrained visual representations for detection. Yet recent findings show that vision foundation models already encode transferable detection knowledge, while further adaptation can impair generalization. This motivates a shift from backbone adaptation to knowledge readout. Conventional linear probing offers a direct way to…
- **[Seeing the Right Context: Grounded On-Policy Distillation for Remote Sensing](https://arxiv.org/abs/2611.34700)**  
  _Yichang Luo, Hourun Zhu, Shixiong Liu et al._ · `cs.CV` · 2026-11-25  
  Remote sensing scene understanding requires multimodal large language models (MLLMs) to interpret queried targets in relation to nearby objects and surrounding structures, which serve as spatial references or define the scope of an answer. However, standard answers and bounding boxes often leave these contextual relationships implicit. Thus, we construct GeoContext-5K to make them explicit in…
- **[ShowNow: Fine-Grained Speculative Streaming for Responsive World Models](https://arxiv.org/abs/2611.34693)**  
  _Yiren Song, Guian Fang, Mike Zheng Shou_ · `cs.CV` · 2026-11-25  
  Interactive world models must generate video continuously while responding promptly to user actions. Real-time throughput alone leaves input latency unresolved: coarse generation blocks delay action updates, and generation after input adds work to the response path. We introduce ShowNow, a fine-grained speculative streaming framework that uses computation available during playback to prepare…
- **[Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models](https://arxiv.org/abs/2611.34681)**  
  _Kyungmin Min, Soyeon Kim, Junseok Kim et al._ · `cs.CV` · 2026-11-25  
  Answering a knowledge-based visual question requires first recognizing the entity in the image and then recalling knowledge about it. Thinking vision-language models (VLMs) reason for thousands of tokens before answering, yet it remains underexplored how well such thinking VLMs perform each of these two steps. We therefore analyze thinking VLMs on this task and make two key observations. (1)…
- **[RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution](https://arxiv.org/abs/2611.34675)**  
  _Chenzhi Liu, Jiehong Lin, Wei Huang et al._ · `cs.RO` · 2026-11-25  
  Robots should adapt to unfamiliar environments and acquire new skills through interaction, then execute those skills efficiently with practice. Vision-language-action policies provide efficient control, but often need additional human demonstrations to handle unfamiliar settings; reasoning agents can discover solutions using broad prior knowledge and robot-control APIs, but repeated deliberation…
- **[Counting Beyond Frames: Codec Motion Tells Frozen Diffusion VLMs How Many](https://arxiv.org/abs/2611.34657)**  
  _Zhuoqin Li, Jiayu Ding, Ge Li_ · `cs.CV` · 2026-11-25  
  Counting how many times something happens is among the simplest questions about a video and among the hardest for video-language models, autoregressive and diffusion alike. The difficulty lies between the frames: a model samples only a few of them, while each repetition unfolds as movement in between. Video codecs already record this movement densely as block displacements, and codec-based video…
- **[Atunda: Building an Afrogenic Dance Movement Dataset for AI-Driven Classification](https://arxiv.org/abs/2611.34649)**  
  _Diego Carrascosa, Tristan Pank, Qudus Onikeku et al._ · `cs.CV` · 2026-11-25  
  This paper introduces Atunda, the first systematically collected video dataset of Afrogenic dance moves, designed for training and evaluating deep learning models for movement classification. The first phase of the dataset includes nearly 400 videos covering 13 distinct dance moves from African and African Diaspora performative culture, making it the first AI-ready resource of its kind. Using…
- **[A Hard Background Pairing Transfers across Classifiers and Images](https://arxiv.org/abs/2611.34645)**  
  _Karl Li_ · `cs.CV` · 2026-11-25  
  An image classifier names the object in an image, and its accuracy is the share of images named correctly. A classifier that names a car on a road may miss the same car pasted onto clouds. Composite benchmarks measure such failures by pasting objects cut from photographs onto backgrounds from other photographs. A pairing puts every object label on a different background label, such as truck on…
- **[Motion Beyond Pixels: Learning Future Visual Representations for Object-Centric Dynamics](https://arxiv.org/abs/2611.34644)**  
  _Chengzhi Zhao, Juelin Li, Zhennan Wang et al._ · `cs.CV` · 2026-11-25  
  Many embodied world models predict future states in latent spaces optimized for RGB reconstruction, which do not explicitly prioritize object-level semantics and geometry relevant to motion generation. We present MotionRep, a visual representation world model that jointly generates future DINO representations and 3D object flow, coupling semantic and geometric information with object-centric…
- **[PRAM: Activating Latent Multimodal Knowledge through Partwise Reasoning](https://arxiv.org/abs/2611.34640)**  
  _Haidong Chen, Ying Guo, Shangze Li et al._ · `cs.CV` · 2026-11-25  
  Emergent cross-modal classification and retrieval enable transfer between modalities without direct paired supervision. However, existing methods often prioritize sample-level alignment, overlooking local discriminative information and partwise statistical relations. To this end, we propose partwise reasoning across modalities (PRAM), which activates latent multimodal knowledge in frozen…
- **[Carrying Feature Ablations Across Sparse Autoencoder Seeds](https://arxiv.org/abs/2611.34637)**  
  _Karl Li_ · `cs.CV` · 2026-11-25  
  A vision encoder turns an image into one vector per patch, refined layer by layer. A sparse autoencoder (SAE) writes each vector of one layer as a sum of learned directions, most with a coefficient of zero. Researchers call each direction a feature and edit the encoder by removing one feature. An SAE trained from another random seed learns different features. Earlier work matches the two SAEs'…

## Last 7 runs

| Date | Fetched | New | Total stored |
|---|---:|---:|---:|
| 2026-11-28 | 100 | 88 | 88 |
| 2026-11-29 | 150 | 38 | 126 |
