'use client';
import { useState } from 'react';
import { api } from '../api-client';

type Props = { projectId: number; onNotes: (v: string)=>void; onCards: (v: string)=>void; onQuiz: (v: string)=>void };
export default function Upload({ projectId, onNotes, onCards, onQuiz }: Props) {
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);

  const go = async () => {
    if (!file) return;
    setBusy(true);
    const form = new FormData();
    form.append('file', file);
    await api.post(`/upload?project_id=${projectId}`, form, { headers: { 'Content-Type': 'multipart/form-data' }});
    const keyText = file.name + ' (transcript/ocr stub)';
    const notes = await api.post('/generate/notes', { project_id: projectId, key: keyText });
    const cards = await api.post('/generate/flashcards', { project_id: projectId, key: keyText });
    const quiz = await api.post('/generate/quiz', { project_id: projectId, key: keyText });
    onNotes(notes.data.notes); onCards(cards.data.flashcards); onQuiz(quiz.data.quiz);
    setBusy(false);
  };

  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <div className="flex gap-3 items-center">
        <input type="file" onChange={(e)=> setFile(e.target.files?.[0] || null)} />
        <button disabled={!file || busy} onClick={go} className="px-3 py-2 rounded-xl bg-blue-600 text-white disabled:opacity-50">Process</button>
      </div>
      <p className="text-sm text-gray-500 mt-2">Upload audio/video/PDF/TXT. Demo triggers generation immediately.</p>
    </div>
  );
}
