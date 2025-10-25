export default function Quiz({ content }: { content: string }) {
  return (
    <div className="p-4 rounded-2xl bg-white shadow">
      <h2 className="font-semibold mb-2">Quiz</h2>
      <pre className="whitespace-pre-wrap text-sm">{content}</pre>
    </div>
  );
}
