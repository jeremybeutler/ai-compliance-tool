import { useEffect, useMemo, useState } from "react";
import AiAnalysisPanel from "../components/AiAnalysisPanel";
import ChatPanel from "../components/ChatPanel";
import EvidenceList from "../components/EvidenceList";
import ComplianceProgress from "../components/ComplianceProgress";
import RequirementCard from "../components/RequirementCard";

import { getRequirements, getReviews, createReview } from "../lib/api";
import type { Review } from "../types/review";

type Framework = {
  id: string;
  name: string;
  version: string;
  description?: string;
};

type Requirement = {
  id: string;               // important for matching reviews
  framework: Framework;
  control_id: string;
  title: string;
  description: string;
};

export default function ComplianceReview() {
  const [chatOpen, setChatOpen] = useState(false);
  const [requirements, setRequirements] = useState<Requirement[]>([]);
  const [reviews, setReviews] = useState<Review[]>([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const reqs = await getRequirements();
        const revs = await getReviews();
        setRequirements(reqs);
        setReviews(revs);
      } catch (err) {
        console.error("Failed to load data:", err);
      } finally {
        setLoading(false);
      }
    }

    loadData();
  }, []);

  const currentRequirement = requirements[currentIndex];

  /* -------------------------------------------
     Compute Progress Stats (Derived State)
  ------------------------------------------- */
  const stats = useMemo(() => {
    const reviewMap = new Map(
      reviews.map((r) => [r.requirement_id, r])
    );

    const counts = {
      passed: 0,
      failed: 0,
      notReviewed: 0,
    };

    for (const req of requirements) {
      const review = reviewMap.get(req.id);

      if (!review) counts.notReviewed++;
      else if (review.status === "PASS") counts.passed++;
      else if (review.status === "FAIL") counts.failed++;
    }

    return counts;
  }, [requirements, reviews]);

  async function handleSubmitReview(
    requirementId: string,
    status: "PASS" | "PARTIAL",
    rationale?: string
  ) {
    try {
      const newReview = await createReview({
        requirement_id: requirementId,
        status,
        rationale,
      });
  
      setReviews(prev => [...prev, newReview]);

      setCurrentIndex(i =>
        i < requirements.length - 1 ? i + 1 : i
      );
    } catch (err) {
      console.error("Failed to submit review", err);
    }
  }

  return (
    <div className="min-h-screen bg-gray-100 p-6 relative">
      <div className="max-w-6xl mx-auto grid grid-cols-12 gap-6">
        
        {/* Compliance Progress */}
        <ComplianceProgress stats={stats} />

        {/* Left Sidebar */}
        <div className="col-span-3 bg-white rounded-xl shadow p-4">
          <EvidenceList />
        </div>

        {/* Main Card */}
        <div className="col-span-6 bg-white rounded-xl shadow p-6 flex flex-col">
          
          {loading && (
            <div className="text-center p-10">Loading requirements...</div>
          )}

          {!loading && currentRequirement && (
            <>
              <RequirementCard 
                requirement={currentRequirement}
                onSubmitReview={handleSubmitReview}
              />
            </>
          )}
        </div>

        {/* Right Sidebar */}
        <div className="col-span-3">
          <AiAnalysisPanel onOpenChat={() => setChatOpen(true)} />
        </div>

      </div>

      {chatOpen && <ChatPanel onClose={() => setChatOpen(false)} />}
    </div>
  );
}