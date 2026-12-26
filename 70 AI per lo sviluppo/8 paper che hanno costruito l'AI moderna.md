---
fonte: instagram
url: https://www.instagram.com/p/DgRue_HCBLA/
creator: "@neuron.machinelearning"
data-video: 2026-11-27
tags: [video, ai, paper, machine-learning]
evergreen: false
autore: ai
stato: non-verificato
---
# 8 paper che hanno costruito l'AI moderna

Lista di lettura 2015-2022: gli 8 paper su cui poggiano i modelli di oggi, tutti gratis su arXiv. Il creator propone di leggerne uno a settimana (2 mesi in tutto).

## Punti utili
1. **Deep Residual Learning for Image Recognition** (ResNet, CVPR 2016), [arxiv.org/abs/1512.03385](https://arxiv.org/abs/1512.03385). Ogni blocco impara solo la differenza rispetto al suo input (skip connection, `x = x + block(x)`): così si allenano reti da 152 strati. 3,57% di errore top-5 su ImageNet. Le skip connection sono dentro ogni transformer.
2. **Attention Is All You Need** (NeurIPS 2017), [arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762). Via la ricorrenza: ogni token guarda tutti gli altri insieme con l'attention, tutto in parallelo e quindi molto più veloce da allenare sulle GPU rispetto alle RNN. 28,4 BLEU su WMT'14 inglese-tedesco. È il transformer, la T di GPT.
3. **BERT: Pre-training of Deep Bidirectional Transformers** (NAACL 2019), [arxiv.org/abs/1810.04805](https://arxiv.org/abs/1810.04805). Nasconde il 15% delle parole e il modello le indovina usando il contesto da entrambi i lati; pre-training una volta, poi fine-tuning su qualsiasi task con un solo strato in più. 340M parametri (BERT-Large). Ha reso "pre-train, poi fine-tune" la ricetta standard.
4. **Scaling Laws for Neural Language Models** (2020), [arxiv.org/abs/2001.08361](https://arxiv.org/abs/2001.08361). La loss scende come una legge di potenza al crescere di dimensione del modello, dati e calcolo: si può prevedere la loss di un modello grande prima di allenarlo. Trend valido su 7 ordini di grandezza di calcolo. È il motivo per cui i laboratori spendono miliardi in modelli più grandi.
5. **Language Models are Few-Shot Learners** (GPT-3, NeurIPS 2020), [arxiv.org/abs/2005.14165](https://arxiv.org/abs/2005.14165). Un transformer da 175 miliardi di parametri impara task nuovi da pochi esempi nel prompt, senza aggiornare i pesi (in-context learning). Allenato su 300 miliardi di token. Il momento in cui il prompt è diventato un modo di programmare i modelli.
6. **Denoising Diffusion Probabilistic Models** (NeurIPS 2020), [arxiv.org/abs/2006.11239](https://arxiv.org/abs/2006.11239). Si aggiunge rumore alle immagini passo dopo passo, si allena una rete a prevedere il rumore, poi la si fa girare al contrario partendo da rumore puro. FID 3,17 su CIFAR-10. Base di Stable Diffusion, DALL·E e modelli tipo Sora.
7. **LoRA: Low-Rank Adaptation of Large Language Models** (ICLR 2022), [arxiv.org/abs/2106.09685](https://arxiv.org/abs/2106.09685). Si congela il modello e si allenano solo due matrici piccole per strato, il cui prodotto è l'aggiornamento. Stessa qualità del fine-tuning completo su molti task, 10.000 volte meno parametri allenabili per GPT-3 e 3 volte meno memoria GPU. Per questo si può fare fine-tuning di un LLM su una sola GPU.
8. **Training Language Models to Follow Instructions with Human Feedback** (InstructGPT, NeurIPS 2022), [arxiv.org/abs/2203.02155](https://arxiv.org/abs/2203.02155). Persone ordinano le risposte, un reward model impara le loro preferenze e il reinforcement learning spinge l'LLM a prendere punteggi alti senza allontanarsi troppo dal modello di partenza (RLHF: SFT → reward model → PPO). Le persone preferivano InstructGPT da 1,3B a GPT-3 da 175B (modello 100 volte più piccolo). È la ricetta che ha trasformato GPT-3 in ChatGPT.

## Collegamenti
- [[AI engineering (iceberg)]]: il lato pratico, cosa serve per portare questi modelli in produzione
- [[10 important finance papers]]: lista simile, ma di finanza

## Da verificare
- Gli arXiv ID sono letti dalle slide: controlla che i link aprano il paper giusto.
- I numeri (3,57%, 28,4 BLEU, 340M, 7 ordini di grandezza, 175B, 300B token, FID 3,17, 10.000×, 100×) sono quelli delle slide.

> [!quote]- Testo del post
> Slide 1: THE READING LIST · 2015 → 2022 — 8 papers that built modern AI. (ResNet, Attention, BERT, Scaling, GPT-3, Diffusion, LoRA, RLHF)
> Slide 2: 1 Deep Residual Learning for Image Recognition — CVPR 2016 · arXiv:1512.03385. What it did: Deeper networks used to get worse, even on training data. ResNet adds a shortcut: each block only learns the difference to its input. Suddenly 152 layers train fine. y = F(x,{Wi}) + x. The number: 3.57% top-5 error on ImageNet, 1st place ILSVRC 2015. Why you should care: Skip connections are inside every transformer you use today. `x = x + block(x)`
> Slide 3: 2 Attention Is All You Need — NeurIPS 2017 · arXiv:1706.03762. What it did: Throw away recurrence. Let every token look at every other token at once with attention. Fully parallel, so it trains on GPUs far faster than RNNs. softmax(QKᵀ/√dk)V. The number: 28.4 BLEU on WMT'14 English → German, a new state of the art. Why you should care: The Transformer. The T in GPT.
> Slide 4: 3 BERT: Pre-training of Deep Bidirectional Transformers — NAACL 2019 · arXiv:1810.04805. What it did: Hide 15% of the words and train the model to fill the gaps, using context from both sides. Pre-train once, then fine-tune on any task with one extra layer. The number: 340M parameters in BERT-Large, state of the art on 11 NLP tasks. Why you should care: Made "pre-train, then fine-tune" the default recipe. `The cat [MASK] on the mat → sat`
> Slide 5: 4 Scaling Laws for Neural Language Models — 2020 · arXiv:2001.08361. What it did: Loss falls as a power law in model size, data and compute, smoothly over many orders of magnitude. You can predict a big model's loss before you train it. L(N) ≈ (Nc/N)^αN, αN ≈ 0.076. The number: 7 orders of magnitude in compute where the trend held. Why you should care: The reason labs started spending billions on bigger models. `loss vs params → a straight line on log-log`
> Slide 6: 5 Language Models are Few-Shot Learners — NeurIPS 2020 · arXiv:2005.14165. What it did: Scale a transformer to 175 billion parameters and it learns new tasks from a few examples in the prompt. No gradient updates. In-context learning. The number: 175B parameters in GPT-3, trained on 300 billion tokens. Why you should care: The moment prompting became a way to program models. `English: cat → French: chat / English: dog → French: ?`
> Slide 7: 6 Denoising Diffusion Probabilistic Models — NeurIPS 2020 · arXiv:2006.11239. What it did: Add noise to images step by step, train a network to predict the noise, then run it backwards from pure static. A simple loss that beats GANs at their own game. The number: 3.17 FID on CIFAR-10, state of the art at the time. Why you should care: The foundation of Stable Diffusion, DALL·E and Sora-style models. `loss = ((net(x_t, t) - eps) ** 2).mean()`
> Slide 8: 7 LoRA: Low-Rank Adaptation of Large Language Models — ICLR 2022 · arXiv:2106.09685. What it did: Freeze the giant model. Train only two tiny matrices per layer whose product is the update. Same quality as full fine-tuning on many tasks. W = W0 + BA, r ≪ d. The number: 10,000× fewer trainable parameters than full fine-tuning GPT-3, 3× less GPU memory. Why you should care: Why you can fine-tune an LLM on one GPU. `y = x @ W0 + (x @ A) @ B  # only A, B learn`
> Slide 9: 8 Training LMs to Follow Instructions with Human Feedback — NeurIPS 2022 · arXiv:2203.02155. What it did: Humans rank answers, a reward model learns their preferences, and RL tunes the LLM to score high without drifting too far. This is RLHF. The number: 100× smaller: people preferred 1.3B InstructGPT over 175B GPT-3. Why you should care: The recipe that turned GPT-3 into ChatGPT. `SFT → reward model → PPO`
> Slide 10: THE HONEST TEST — How many have you actually read? Your score: 0-1 Prompt typist · 2-4 Practitioner · 5-7 Researcher · 8/8 Go write paper #9.
>
> Didascalia: "8 papers that built modern AI. Most engineers have heard of them. Few have actually read them. ResNet → Attention → BERT → Scaling Laws → GPT-3 → Diffusion → LoRA → RLHF. Every model you use today stands on these 8 PDFs: deeper networks, the transformer, pre-training, the scaling rules, in-context learning, image generation, cheap fine-tuning and human feedback. All of them are free on arXiv. Read one per week and you're done in 2 months. Comment "PAPERS" and I'll DM you all 8 links."
