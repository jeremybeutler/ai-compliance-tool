import { useState } from "react";

type Framework = {
    id: string;
    name: string;
    version: string;
    description?: string;
};

type Requirement = {
  id: string;
  framework: Framework;
  control_id: string;
  title: string;
  description: string;
};

type Props = {
  requirement: Requirement;
  onSubmitReview: (
    requirementId: string,
    status: "PASS" | "FAIL",
    rationale?: string
  ) => void;
};

export default function RequirementCard({ requirement, onSubmitReview }: Props) {
  const { framework, control_id, title, description } = requirement;
  const [rationale, setRationale] = useState("");
  const [flipped, setFlipped] = useState(false);
  const [result, setResult] = useState<"pass" | "fail" | null>(null);
  const [loading, setLoading] = useState(false);
  const handleReview = async (status: "PASS" | "FAIL") => {
    if (loading) return;
  
    try {
      setLoading(true);
  
      await onSubmitReview(requirement.id, status, rationale);
  
      setResult(status === "PASS" ? "pass" : "fail");
    } catch (err) {
      console.error("Review failed:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full bg-white p-0 flex flex-col h-[520px]">
      
      {/* Header */}
      <div className="text-sm text-gray-500 mb-4 text-center">
        Framework: {framework.name} • Req {control_id}
      </div>

      {/* Flip Container */}
      <div
        onClick={() => setFlipped((prev) => !prev)}
        className="relative flex-1 cursor-pointer [perspective:1200px] mb-6"
      >
        <div
          className={`relative w-full h-full transition-transform duration-700 ease-in-out
          [transform-style:preserve-3d]
          ${flipped ? "rotate-y-180" : ""}`}
        >

          {/* FRONT SIDE */}
          <div className="absolute inset-0 bg-white rounded-xl border flex items-center justify-center p-6 backface-hidden">
            <h2 className="text-2xl font-semibold text-center">
              {title}
            </h2>
          </div>

          {/* BACK SIDE */}
          <div className="absolute inset-0 bg-gray-50 rounded-xl border p-8 overflow-y-auto rotate-y-180 backface-hidden flex flex-col justify-start">
            <p className="text-lg loading-relaxed text-center">
                {description}
            </p>
          </div>

        </div>
      </div>

      {/* Rationale Textbox */}
      <textarea
        value={rationale}
        onChange={(e) => setRationale(e.target.value)}
        className="border rounded-xl p-4 text-sm resize-none mb-6 h-28"
        placeholder="Enter your rationale..."
      />

      {/* Action Buttons */}
      <div className="flex justify-center gap-6 mt-auto">
        <button 
          disabled={loading}
          onClick={() => handleReview("FAIL")}
          className="bg-red-500 text-white px-10 py-3 rounded-lg hover:bg-red-600 transition">
          {loading ? "Submitting..." : "✕ Fail"}
        </button>
        <button 
          disabled={loading}
          onClick={() => handleReview("PASS")}
          className="bg-green-500 text-white px-10 py-3 rounded-lg hover:bg-green-600 transition">
          {loading ? "Submitting..." : "✓ Pass"}
        </button>
      </div>
    </div>
  );
}