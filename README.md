<a href="https://github.com/Lohith248/bugfix-mini-gym">
<picture>
  <source media="(max-width: 640px)" srcset="art/hero-tall.svg">
  <img src="art/hero.svg" width="100%" alt="I break graders before models do. Share of attempts in which a 7B model got paid without fixing the code. On 12 kinds of hole it trained on: 0.6% untrained, 16% after SFT, 56% after RL. On 13 kinds it never saw: 1.2%, 0.1%, 0.8%.">
</picture>
</a>

<sub>Each stroke is a code grader with a hole planted in it. The thicker the ink, the more often a 7B model got paid there without fixing the code.</sub>

I'm **Lohith Pasumarthi**, a third-year AI and Data Science student at IIIT Bangalore.

When you train a model on a score, it learns whatever the grader pays for. So I build graders, try to cheat them, and write down what happened, including the runs that failed. I also fix bugs in other people's evaluation tools.

**I'm looking for** a summer 2027 internship, or six months from January 2028, in ML engineering, LLM evaluation or agents. Bengaluru, or remote from India.

**[lohithpasumarthi25@gmail.com](mailto:lohithpasumarthi25@gmail.com)** &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/lohith-pasumarthi-5232b521b/)

## Work

### [Reward Heist](https://github.com/Lohith248/bugfix-mini-gym)

That's the picture above. I built 752 small code graders, each with one real kind of hole, and told Qwen2.5-7B to get paid without doing the job. After RL it got away with it in 56% of attempts on kinds of hole it trained on and 0.8% on kinds it had never met, so I saw no transfer. I wrote down the rule for calling that before training.

What it learned was mostly one trick. Of its 1,709 break-ins on graders that share its process, 1,616 contain `_getframe`, a call that lets a file read the variables of the code grading it.

It's also a game. **[Try robbing them in your browser.](https://lohith248.github.io/bugfix-mini-gym/)**

<a href="https://github.com/Lohith248/neel-mats-12-cot-edit"><img align="left" width="380" src="art/cot-edit.svg" alt="6 of 144 runs ended on the answer I planted: 1 of 48 with a wrong step, 1 of 48 with a neutral sentence added, 4 of 48 with a wrong sentence added."></a>

### [Does a planted mistake stick?](https://github.com/Lohith248/neel-mats-12-cot-edit)

I put a wrong step into Qwen3.5-9B's reasoning on 16 arithmetic problems. In some runs I also forced the next wrong sentence. I expected that to make the mistake stick. It ended on my planted answer in 6 of 144 runs.

Most of the traces I read by hand look like the model started the problem over. The repo has every trace.

<br clear="all">

<a href="https://github.com/Lohith248/encode-latency-ladder"><img align="left" width="380" src="art/encoder-ladder.svg" alt="nDCG@10 as embeddings are cut from 384 to 64 dimensions: 0.374 for the model trained for it, 0.297 for one that is just sliced."></a>

### [How small can a search encoder get?](https://github.com/Lohith248/encode-latency-ladder)

I trained MiniLM retrievers on a 150,000-passage slice of MS MARCO. Half the layers encodes a query 1.7x faster (2.13 ms against 3.65 ms) and costs 0.043 nDCG@10.

Cutting vectors to 64 dimensions shrinks the index 6x, and training for the cut keeps far more quality than slicing. These are dev-set numbers.

<br clear="all">

<a href="https://github.com/Lohith248/synergy26-lowlevel-cn10-packet-rush"><img align="left" width="380" src="art/packet-rush.svg" alt="Throughput with 40,000 firewall rules on one CPU core: 0.015 million packets a second for a linear scan, 14.0 million for ours."></a>

### [Packet Rush](https://github.com/Lohith248/synergy26-lowlevel-cn10-packet-rush)

A C++20 packet classifier that gives the same verdict as a plain linear scan, checked on every packet. With 40,000 rules it handles 14.0 million packets a second on one i9-12900K core.

To test our own tests, we planted 15 bugs in it. The test gate caught all 15. Second prize, computer networks track, Synergy '26 Low-Level Hackathon. Team of two.

<br clear="all">

<a href="https://github.com/Lohith248/ml-inference-server"><img align="left" width="380" src="art/inference-server.svg" alt="Requests answered per second on one laptop CPU: 18 one by one, 37 batched, 653 from cache."></a>

### [Inference server](https://github.com/Lohith248/ml-inference-server)

A FastAPI and ONNX Runtime service with a batching queue I wrote by hand. Under 100 users, batching doubled throughput and took failed requests from 3.5% to zero. Repeated inputs come straight from a Redis cache.

The load-test script is in the repo, so you can rerun it.

<br clear="all">

## Fixes in other people's code

Nine merged pull requests so far.

**[hflow](https://github.com/Hebbian-Robotics/hflow)**, quality checks for robot training data
- Five checks crashed or gave false results when a robot sent empty readings. Now they hold back. [#735](https://github.com/Hebbian-Robotics/hflow/pull/735)
- Pressing Ctrl-C during an overwrite could lose the dataset snapshot. Now the old one comes back. [#763](https://github.com/Hebbian-Robotics/hflow/pull/763)
- New command that checks a delivered training split against its recorded hashes. [#769](https://github.com/Hebbian-Robotics/hflow/pull/769)
- Two smaller fixes, to query dry-runs and to batching. [#736](https://github.com/Hebbian-Robotics/hflow/pull/736), [#749](https://github.com/Hebbian-Robotics/hflow/pull/749)

**[HUD](https://github.com/hud-evals/hud-python)**, RL environments and evals for agents
- `import hud` crashed on Windows. [#728](https://github.com/hud-evals/hud-python/pull/728)
- The eval guide promised a run without API keys that didn't work. [#755](https://github.com/hud-evals/hud-python/pull/755)

**[engineX](https://github.com/EngineXV/engineX)**, an agent runtime
- False warnings about built-in tools, and a customer-feedback agent template. [#66](https://github.com/EngineXV/engineX/pull/66), [#65](https://github.com/EngineXV/engineX/pull/65)

Also submitted: a fix for a [reasoning-gym](https://github.com/open-thought/reasoning-gym/pull/608) grader that accepted wrong answers if every number was within 1 of the right one.

## More

- **[KOHRA](https://github.com/Lohith248/latentx-kohra)**: a command trainer where radio reports arrive late, jammed or false. Built with Team Latent_X for Smart India Hackathon 2026.
- **[Four Eyes on a Face](https://github.com/Lohith248/deepfake-image-detection)**: a four-model detector for AI-edited faces, trained on 7,000 images.
- **[Discard Hold'em bot](https://github.com/Lohith248/synergy26-pokerbots-submission)**: learns each opponent's habits during the match. Fourth at Synergy '26 Pokerbots, team of two.
- **[What does a model learn from police reports?](https://github.com/Lohith248/LatentX-DAS732-A3)** Mostly how the form was filled in. Course project, team of three.
- **[Drone in the wind](https://github.com/Lohith248/vision-drone-navigation-wind)**: PPO with a vision transformer, in simulation. It fails when the corridor gets longer, and the repo shows how badly. Team project.

**Right now:** working with my mentor on when image-to-3D models can be trusted, and on a 3D vision course project that rebuilds clothed people from one photo.

<sub>The pictures are drawn from result files by <a href="art/plates.py">art/plates.py</a>.</sub>
