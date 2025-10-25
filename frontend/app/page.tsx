'use client';
import { useState } from 'react';
import { api } from './api-client';
import Upload from './components/Upload';
import Notes from './components/Notes';
import Flashcards from './components/Flashcards';
import Quiz from './components/Quiz';
import Chat from './components/Chat';

export default function Home() {
  const [projectId, setProjectId] = useState<number | null>(null);
  const [notes, setNotes] = useState('');
  const [cards, setCards] = useState('');
  const [quiz, setQuiz] = useState('');

  const createProject = async () => {
    const name = prompt('Project name?') || 'My Project';
    const { data } = await api.post('/projects?name=' + encodeURIComponent(name));
    setProjectId(data.id);
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">TurboAI‑Free</h1>
        <button onClick={createProject} className="px-3 py-2 rounded-xl bg-black text-white">New Project</button>
      </div>

      {projectId && (
        <Upload projectId={projectId} onNotes={setNotes} onCards={setCards} onQuiz={setQuiz} />
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Notes content={notes} />
        <Chat projectId={projectId} />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Flashcards content={cards} />
        <Quiz content={quiz} />
      </div>
    </div>
  );
}
