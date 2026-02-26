export default function HumanRationale() {
    return (
      <div className="grid grid-cols-1 gap-6">
        <div>
          <h3 className="font-semibold mb-2">Human Rationale</h3>
          <textarea
            className="w-full h-24 border rounded-lg p-2 text-sm"
            placeholder="Enter your rationale..."
          />
        </div>
      </div>
    );
  }
  