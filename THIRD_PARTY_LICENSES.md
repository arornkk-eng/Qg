# Third-party software

This repository contains a modified version of PlayCanvas SuperSplat 2.32.3. SuperSplat and PlayCanvas Engine are distributed under the MIT License. The original SuperSplat license is preserved in `supersplat-editor/LICENSE`.

Grounding DINO is used through Hugging Face Transformers. SAM 2 source must be installed from Meta's official repository. Both source code and model weights remain subject to their respective upstream licenses and terms.

Other principal dependencies include PyTorch, torchvision, Transformers, FastAPI, NumPy and SciPy. Their copyright notices and licenses remain with their respective authors.

Model weights are not included in this Git repository. Run `tools/download_models.py` and review upstream terms before redistribution or commercial use.
