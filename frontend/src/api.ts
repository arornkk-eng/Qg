const BASE = '/api';

export type ProjectUpload = {
  ply_id: string;
  filename: string;
  size: number;
  url: string;
};

export async function uploadProject(file: File): Promise<ProjectUpload> {
  const form = new FormData();
  form.append('file', file);
  const response = await fetch(`${BASE}/projects`, { method: 'POST', body: form });
  if (!response.ok) {
    const detail = await response.json().then(value => value.detail).catch(() => response.statusText);
    throw new Error(detail || `上传失败 HTTP ${response.status}`);
  }
  return response.json();
}
