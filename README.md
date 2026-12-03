# RescueAI: Low-Resource Urdu Speech & Language AI for Emergency Dispatch

RescueAI is an end-to-end Urdu speech-to-speech emergency agent. It transcribes an emergency call, detects urgency, filters prank calls, and drafts a dispatch decision. A human operator must approve every decision before it is carried out.

I built it as my undergraduate thesis at GIKI (supervisor: Dr. Shahab Ansari, 2025–2026) after commercial speech recognition failed on regional Urdu dialects.

**Award:** 1st Place Overall (Gold Medal), Industrial Open House 2026, GIKI. Ranked first among 150+ capstone projects by 60+ industry judges.

---

## Pipeline

```
Caller audio (Urdu)
   │
   ▼
1. Speech recognition ─── Whisper-small, fine-tuned for Urdu
   │
   ▼
2. Prank / spam filter ── XLM-RoBERTa classifier
   │
   ▼
3. Urgency detection ──── Alif-1.0-8B, adapted with QLoRA
   │
   ▼
4. Human approval ─────── LangGraph safety breakpoint: operator approves or edits
   │
   ▼
5. Spoken response ────── MMS-VITS Urdu text-to-speech
```

The agent never dispatches on its own. LangGraph breakpoints pause the graph at every dispatch step until a human operator approves it.

## Results

| Component | Model | Result |
| --- | --- | --- |
| Urdu ASR | Whisper-small (fine-tuned) | WER 39.38% → **35.44%** on Common Voice 16.1 Urdu (10.0% relative reduction) |
| Prank / spam call detection | XLM-RoBERTa | **F1 0.98** |
| Urgency detection | Alif-1.0-8B + QLoRA | |
| Urdu speech synthesis | MMS-VITS | |

## Data and models

- **Dataset:** 5,000 simulated Urdu emergency calls, built and annotated for this project. See [huggingface.co/datasets/abeeranajam31/urdu-emergency-calls](https://huggingface.co/datasets/abeeranajam31/urdu-emergency-calls)
- **Models:** fine-tuned Whisper-small-Urdu and MMS-TTS Urdu. See [huggingface.co/abeeranajam31](https://huggingface.co/abeeranajam31/models)

All released under the MIT licence.

## Repository structure

```
config/     configuration files
data/       data loading and preprocessing
examples/   example inputs
scripts/    training and evaluation scripts
src/        pipeline source code
tests/      tests
```

## Setup

```bash
git clone https://github.com/abeeranajam31/RescueAI.git
cd RescueAI
pip install -r requirements.txt
pip install -e .
```

## Usage

```bash
# Run the pipeline on an example call
python scripts/<RUN_SCRIPT>.py --input examples/<EXAMPLE_FILE>
```

## Limitations

- **Simulated data.** The training and evaluation calls are simulated, not recorded from real emergency services.
- **Research prototype.** RescueAI has not been deployed in a live dispatch system.
- **ASR errors.** Even after fine-tuning, word error rate remains high (35.44%), especially on regional dialects. This is the main reason a human operator stays in the loop.

## Related work

- [Emergency Response Benchmark](https://github.com/abeeranajam31/Evaluating-LLMs-For-Emergency-Response): evaluating LLM safety and over-refusal in emergency scenarios
- [OntoLex-Urdu-KG](https://github.com/abeeranajam31/ontolex-urdu-kg): Urdu emergency lexicon as a knowledge graph linked to Wikidata
- Najam, A. (2026). *RescueAI: Low-Resource Urdu Speech & Language AI.* Undergraduate thesis, GIKI.

## Author

**Abeera Najam** · [Portfolio](https://abeeras-stack.vercel.app) · [Hugging Face](https://huggingface.co/abeeranajam31)
