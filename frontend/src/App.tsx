import { useCallback, useRef, useState } from 'react';

import './App.css';
import { uploadProject } from './api';

export default function App() {
  const input = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState(false);
  const [dragging, setDragging] = useState(false);
  const [message, setMessage] = useState('');

  const openFile = useCallback(async (file: File) => {
    if (!file.name.toLowerCase().endsWith('.ply')) {
      setMessage('仅支持 3D Gaussian PLY 文件');
      return;
    }
    setBusy(true);
    setMessage('正在上传模型…');
    try {
      const project = await uploadProject(file);
      const source = `${location.origin}${project.url}`;
      const editor = `/splat-editor/index.html?load=${encodeURIComponent(source)}` +
        `&filename=${encodeURIComponent(project.filename)}&task_id=${project.ply_id}`;
      location.href = editor;
    } catch (error) {
      setMessage(error instanceof Error ? error.message : '上传失败');
      setBusy(false);
    }
  }, []);

  return <main className="shell">
    <section className="card">
      <div className="eyebrow">Qg Semantic 3D Editor</div>
      <h1>导入 Gaussian PLY<br />开始语义识别与编辑</h1>
      <p className="intro">开放词汇识别、SAM 2 精细分割、多视角深度投射、3D 补全、独立语义图层和场景理解。</p>
      <button
        className={`drop ${dragging ? 'dragging' : ''}`}
        disabled={busy}
        onClick={() => input.current?.click()}
        onDragOver={event => { event.preventDefault(); setDragging(true); }}
        onDragLeave={() => setDragging(false)}
        onDrop={event => {
          event.preventDefault();
          setDragging(false);
          const file = event.dataTransfer.files[0];
          if (file) void openFile(file);
        }}
      >
        <span className="icon">＋</span>
        <strong>{busy ? '正在处理…' : '选择或拖入 .ply 文件'}</strong>
        <small>支持任意标准 3D Gaussian Splatting PLY</small>
      </button>
      <input ref={input} hidden type="file" accept=".ply" onChange={event => {
        const file = event.target.files?.[0];
        if (file) void openFile(file);
      }} />
      {message && <div className="message">{message}</div>}
      <div className="features">
        <span>Grounding DINO</span><span>SAM 2</span><span>SuperSplat</span><span>3D Semantic Layers</span>
      </div>
    </section>
  </main>;
}
