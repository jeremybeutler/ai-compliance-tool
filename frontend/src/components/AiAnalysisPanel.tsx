type Props = {
  onOpenChat?: () => void;
};

export default function AiAnalysisPanel({ onOpenChat }: Props) {
  return (
    <div className="bg-white rounded-xl shadow p-4 space-y-4">
      <h2 className="font-semibold text-lg">AI Analysis</h2>

      <div className="bg-yellow-100 p-3 rounded-lg text-sm">
        <div><strong>Status:</strong> Partially Met</div>
        <div><strong>Confidence:</strong> Medium</div>
      </div>

      <div className="text-sm space-y-1">
        <h3 className="font-semibold">Summary</h3>
        <p>
          Multi-factor authentication is enforced, but there is no formal
          device authorization policy.
        </p>
      </div>

      <div className="text-sm">
        <h3 className="font-semibold">Why?</h3>
        <ul className="space-y-1">
          <li>✅ MFA enforced</li>
          <li>❌ No documented device authorization policy</li>
        </ul>
      </div>

      <div className="space-y-2">
        <button className="w-full border rounded-lg py-2 text-sm hover:bg-gray-50">
          What evidence is missing?
        </button>
        <button className="w-full border rounded-lg py-2 text-sm hover:bg-gray-50">
          What assumptions are you making?
        </button>
      </div>

      {onOpenChat && (
        <div className="pt-2">
          <button
            onClick={onOpenChat}
            className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition"
          >
            💬 Open Full AI Chat
          </button>
        </div>
      )}
    </div>
  );
}