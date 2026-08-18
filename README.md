# Qg Semantic 3D Editor

本地 3D Gaussian 语义识别与编辑器。导入已有 `.ply` 模型后，可以执行开放词汇识别、SAM 2 实例分割、多视角深度投射、3D 补全、独立语义图层和场景关系分析。本仓库不包含 3D 重建或建模流程。

## 功能

1. 导入任意标准 3D Gaussian Splatting PLY。
2. Grounding DINO Tiny 开放词汇检测，支持常见室内对象及汽车。
3. SAM 2.1 Hiera Tiny 自动精修和点击提示分割。
4. 三视角 RGB、深度与 coverage 融合。
5. 2D mask GPU 投射到 Gaussian。
6. SciPy KD 树与局部 PCA 约束的 3D 补全。
7. 会话级语义图层、连续自动命名、重命名、删除、标签显示、撤销和重做。
8. 当前相机视角下的对象空间关系、用途和快照。
9. 完整发布修改版 SuperSplat 源码及可直接运行构建。
10. 相机移动时使用 Objects365 YOLO26n 显示实时预览框，正式分割时自动暂停。
11. 同一物体可从新视角继续识别并合并到已有语义图层。

## 环境

已验证环境：Windows 11、Python 3.13、Node.js 24、CUDA 12.8、NVIDIA GPU 6 GB 以上显存。

## 安装

```powershell
py -3.13 -m venv venv
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu128
venv\Scripts\python.exe -m pip install -r requirements.txt

git clone https://github.com/facebookresearch/sam2.git third_party/sam2
$env:SAM2_BUILD_CUDA="0"
venv\Scripts\python.exe -m pip install --no-build-isolation -e third_party/sam2
venv\Scripts\python.exe tools\download_models.py

npm --prefix frontend ci
```

仓库已包含编辑器生产构建。只有修改编辑器源码时才需要：

```powershell
powershell -ExecutionPolicy Bypass -File tools\build_editor.ps1
```

## 启动

```powershell
.\run_backend.bat
.\run_frontend.bat
```

打开 `http://127.0.0.1:5173`，拖入 `.ply` 文件。上传完成后自动进入修改版 SuperSplat 编辑器。点击底部“分割”开始识别，点击“理解”分析已保存语义图层。

## 模型与数据

模型权重、用户 PLY、语义图层及快照不会提交 Git：

```text
models/
data/projects/
data/layers/
```

语义图层仅在当前编辑器页面会话内保留。打开时会清理上次残留，关闭或刷新时再清理。

## 依赖状态

当前 SuperSplat 锁定 ESLint 9 兼容版本，`npm audit` 为 0 项已知漏洞。生产构建不发布 source map。

## 修改版 SuperSplat

源码位于 `supersplat-editor/`，基于 PlayCanvas SuperSplat 2.32.3。主要修改包括 RGBD 捕获、coverage 深度置信度、语义 GPU 相交、多视角投票、Gaussian 补全、语义图层、场景理解和 Service Worker 更新机制。

原始项目：https://github.com/playcanvas/supersplat

SuperSplat MIT 许可证保留在 `supersplat-editor/LICENSE`。第三方说明见 `THIRD_PARTY_LICENSES.md`。

## 配置

```text
SEMANTIC_DETECTOR=auto
GROUNDING_DINO_MODEL=models/grounding-dino-tiny
GROUNDING_DINO_BOX_THRESHOLD=0.30
GROUNDING_DINO_TEXT_THRESHOLD=0.25
SAM2_CHECKPOINT=models/sam2.1_hiera_tiny.pt
SAM2_MODEL_CONFIG=configs/sam2.1/sam2.1_hiera_t.yaml
ZIPSPLAT_CORS_ORIGINS=http://localhost:5173
```

`SEMANTIC_DETECTOR=auto` 优先使用本地 Grounding DINO，失败时回退 Mask R-CNN。模型权重不包含在仓库中。

正式分割每次按置信度最多保留 7 个实例。可通过 `MAX_SEMANTIC_INSTANCES` 调整。实时预览默认使用本地 `yolo26n-objv1-150.pt`（Objects365），权重不提交 Git，也可设置：

```text
REALTIME_YOLO_MODEL=yolo26n-objv1-150.pt
REALTIME_YOLO_CONFIDENCE=0.35
REALTIME_YOLO_IMAGE_SIZE=640
REALTIME_YOLO_MAX_DETECTIONS=15
REALTIME_YOLO_WARMUP=0
```
