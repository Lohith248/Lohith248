## Lohith Pasumarthi

Third-year B.Tech student in AI and Data Science at IIIT Bangalore, graduating July 2028.

I work on evaluation for LLMs and RL: I build graders and environments, then check what a model actually learns from them. Most of my recent work is about graders that pay for the wrong thing.

Looking for a summer 2027 internship, or six months from January 2028, in ML engineering, LLM evaluation or agents. Bengaluru, or remote from India.

[lohithpasumarthi25@gmail.com](mailto:lohithpasumarthi25@gmail.com) · [LinkedIn](https://www.linkedin.com/in/lohith-pasumarthi-5232b521b/)

### Projects

**[Reward Heist](https://github.com/Lohith248/bugfix-mini-gym)**: 752 small code graders, each with one known kind of hole, used as an RL environment. I trained Qwen2.5-7B with SFT and then GRPO to get paid without fixing the code. After RL it got paid in 56% of attempts on the 12 kinds of hole it trained on and 0.8% on 13 kinds it never saw, so no transfer was shown. Most of the trained break-ins (1,616 of 1,709 on graders that share its process) contain the same call, `_getframe`. There is also a [browser version](https://lohith248.github.io/bugfix-mini-gym/).

<img src="art/heist.svg" width="560" alt="Share of attempts where the model got paid without fixing the code. Trained-on holes: 0.6% untrained, 16% after SFT, 56% after RL. Unseen holes: 1.2%, 0.1%, 0.8%.">

<sub>One stroke per grader; darker means the model got paid there more often.</sub>

**[Editing a model's reasoning](https://github.com/Lohith248/neel-mats-12-cot-edit)**: I planted a wrong step in Qwen3.5-9B's reasoning on 16 arithmetic problems, sometimes forcing the next wrong sentence too. It ended on the planted answer in 6 of 144 runs. In most traces I read, the model seems to restart the problem. All traces are in the repo.

**[Encoder size vs. speed](https://github.com/Lohith248/encode-latency-ladder)**: MiniLM dual encoders on a 150k-passage MS MARCO slice. Half the layers encodes a query 1.7x faster (2.13 vs 3.65 ms) for 0.043 less dev nDCG@10. At 64 dimensions, training for the cut keeps much more quality than slicing (0.374 vs 0.297).

**[Packet Rush](https://github.com/Lohith248/synergy26-lowlevel-cn10-packet-rush)**: a C++20 packet classifier checked against a linear scan on every packet; 14.0M packets/s with 40,000 rules on one core. We planted 15 bugs to test our tests, and the gate caught all 15. Second prize, Synergy '26 Low-Level Hackathon (networks track), team of two.

**[Inference server](https://github.com/Lohith248/ml-inference-server)**: FastAPI and ONNX Runtime with a hand-written batching queue and a Redis cache. Under 100 users, batching took throughput from 18 to 37 requests/s and failed requests from 3.5% to zero. The load test is in the repo.

### Open-source contributions

Nine merged pull requests.

- **[hflow](https://github.com/Hebbian-Robotics/hflow)** (data checks for robot training): five checks gave false results on empty readings ([#735](https://github.com/Hebbian-Robotics/hflow/pull/735)); an interrupted overwrite could lose the snapshot ([#763](https://github.com/Hebbian-Robotics/hflow/pull/763)); a command to check a delivered split against its hashes ([#769](https://github.com/Hebbian-Robotics/hflow/pull/769)); two smaller fixes ([#736](https://github.com/Hebbian-Robotics/hflow/pull/736), [#749](https://github.com/Hebbian-Robotics/hflow/pull/749)).
- **[HUD](https://github.com/hud-evals/hud-python)** (agent RL environments and evals): `import hud` crashed on Windows ([#728](https://github.com/hud-evals/hud-python/pull/728)); the eval guide's no-key local run didn't work ([#755](https://github.com/hud-evals/hud-python/pull/755)).
- **[engineX](https://github.com/EngineXV/engineX)** (agent runtime): false warnings about built-in tools ([#66](https://github.com/EngineXV/engineX/pull/66)) and a feedback-agent template ([#65](https://github.com/EngineXV/engineX/pull/65)).

Open: a [reasoning-gym](https://github.com/open-thought/reasoning-gym/pull/608) grader that accepted wrong answers when every number was within 1 of the right one.

### Other work

- [KOHRA](https://github.com/Lohith248/latentx-kohra): a command trainer where radio reports arrive late, jammed or false. Team Latent_X, Smart India Hackathon 2026.
- [Deepfake face detection](https://github.com/Lohith248/deepfake-image-detection): a four-model ensemble for AI-edited faces.
- [Discard Hold'em bot](https://github.com/Lohith248/synergy26-pokerbots-submission): models each opponent during the match. Fourth at Synergy '26 Pokerbots, team of two.
- [Police-report analysis](https://github.com/Lohith248/LatentX-DAS732-A3): what a model learns from crime reports is mostly how the form was filled in. Course project, team of three.
- [Drone navigation in wind](https://github.com/Lohith248/vision-drone-navigation-wind): PPO with a vision transformer in simulation; the repo shows where it fails. Team project.

Currently working with my mentor on when image-to-3D models can be trusted, and on a course project that rebuilds clothed people from one photo.
