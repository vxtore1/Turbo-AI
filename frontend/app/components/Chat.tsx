'use client';
import { useState } from 'react';
import { api } from '../api-client';

export default function Chat({ projectId }: { projectId: number | null }) {
  const [q, setQ] = useState('');
  const [a, setA] = useState('');
  const ask = async () => {
    if (!projectId) return;
    const { data } = await api.post('/chat', { project_id: projectId, question: q });
    setA(data.answer);
  };
  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <h2 className="font-semibold mb-2">Chat</h2>
      <div className="flex gap-2">
        <input className="flex-1 border px-3 py-2 rounded-xl" value={q} onChange={e=>setQ(e.target.value)} placeholder="Ask about your notes..." />
        <button onClick={ask} className="px-3 py-2 rounded-xl bg-green-600 text-white">Ask</button>
      </div>
      <pre className="mt-3 whitespace-pre-wrap text-sm">{a}</pre>
    </div>
  );
}
