# Datasets and models considered

Checked in November 2026, from the Hugging Face (HF) public API and model and dataset cards, Kaggle's public
metadata, Zenodo and the linked papers. The question for each was whether a free, public tool could use and
redistribute it.

| Item | Decision |
| --- | --- |
| General image–text models: SigLIP and SigLIP 2 (Google, Apache-2.0), OpenAI CLIP (MIT), OpenCLIP (MIT) | **Usable.** Openly licensed and published by credible developers. This tool uses SigLIP base. |
| FGVC-Aircraft (Oxford VGG) | **Not used.** Images are for non-commercial research only, the photographers keep copyright, and it is mostly civil aircraft. |
| Kaggle "Military Aircraft Detection Dataset" and its HF mirrors | **Not used.** Licence "Unknown" on Kaggle, and no source is given for the images. |
| HF re-uploads tagged Apache-2.0 or MIT | **Not used.** An uploader's licence tag doesn't clear the photographers' copyright. |
| MTARSI, MAR20 (satellite) | **Not used.** Aircraft seen from above, not the views in news photos. MAR20 has no licence. |
| Military aircraft classifiers on HF from individuals | **Not used.** Training data with unclear rights, accuracy reported only on their own splits. |
| Classifiers trained on FGVC-Aircraft | **Not used.** They inherit FGVC's non-commercial terms and cover civil aircraft. |
| TerminalAero/aircraft-id-v7 | **Not used.** CC BY-NC 4.0, civil airliners only. |

So the reference photos were collected from Wikimedia Commons instead, keeping only public domain, CC0, CC BY,
CC BY-SA and Open Government Licence files, with each photo's author, licence and page recorded in `credits.json`.
